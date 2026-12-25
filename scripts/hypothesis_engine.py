#!/usr/bin/env python3
"""Hypothesis Engine — an autonomous, deterministic research pipeline.

Explores free scholarly APIs, stakes each finding as a falsifiable Claim in the
repo's epistemic machinery, collects word-count votes on them from other
sources (a hint, never a test), reformulates claims that a measurement refuted
(counting escape hatches), scans for hidden variables in the residuals, and
consolidates the claims into hypothesis drafts.

Stdlib only and no LLM in the loop, so it runs free on a GitHub runner and
produces the same output for the same inputs. Design doc:
`design/hypothesis_engine.md`.

    python scripts/hypothesis_engine.py --dry-run
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from datetime import date, datetime
from math import log2
from statistics import median
from collections import Counter
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple
from xml.etree import ElementTree

# The engine stakes claims in the repo's own machinery rather than carrying a
# second copy of it (see CLAUDE.md: grounding/ is the canonical home).
REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

try:
    from grounding.core.claims import Claim as _RepoClaim
    from grounding.core.claims import DependencyTree as _RepoTree
    from grounding.core.epistemics import classify_falsifiability
except ImportError as exc:  # pragma: no cover - only if run outside the repo
    raise SystemExit(
        "hypothesis_engine must run from inside curly-octo-happiness "
        f"(cannot import the grounding package: {exc})")

try:
    from grounding.core.memory import EpisodicMemory
except ImportError:  # pragma: no cover
    EpisodicMemory = None

USER_AGENT = "curly-octo-happiness-hypothesis-engine/1.0 (+https://github.com/JinnZ2/curly-octo-happiness)"
TIMEOUT = 20
DEFAULT_SLEEP = 1.0

# Semantic Scholar answers unauthenticated traffic with HTTP 429 almost every
# time (the 2026-08-31 live run lost 6 of 7 queries to it). Two remedies, both
# additive: back off and retry on transient statuses, and send an API key when
# one is provided. Without a key the source still works when the shared pool
# has room; with one it gets its own quota.
S2_HOST = "api.semanticscholar.org"
S2_API_KEY_ENV = "S2_API_KEY"
RETRY_STATUSES = frozenset({429, 500, 502, 503, 504})
RETRY_BACKOFF = (2.0, 4.0, 8.0)   # seconds; also the retry count
RETRY_AFTER_CAP = 30.0            # never trust a server to hold the run longer

# Stage 6 gates, mirroring modules/hnd.py.
RESIDUAL_THRESHOLD = 0.1
CORRELATION_THRESHOLD = 0.5
# A residual that barely moves cannot be explained by anything; correlating it
# reads noise as signal. Same discipline as the BET spread guard in dormancy.py.
RESIDUAL_SPREAD_FLOOR = 0.05
# Pearson r on three points is not evidence, whatever its magnitude.
MIN_BUCKETS = 4
# A residual built from a prior nobody tested is not a measurement. Beta(1,1)
# carries zero Fisher information about the world, so a topic must have at least
# this many standing test outcomes before its residuals mean anything at all.
MIN_STANDING_TESTS = 8
# Above this, a candidate is indistinguishable from the clock and no amount of
# data separates the two; refusing is the only honest verdict (Reichenbach).
COLLINEAR_WITH_CLOCK = 0.98
# Floor on Kish's effective sample size, *calibrated* rather than chosen: see
# `calibrate_scan`, which measures the scan's false-positive rate on synthetic
# null corpora and returns the loosest floor that holds a 5% rate. Without any
# floor the scan fired on 36% of corpora containing no driver at all -- the
# same lesson damage.py records for CUSUM, that a criterion sound in theory has
# to have its operating characteristic measured on the data it will see.
#
# The measurement also corrected a guess. 6.0 looked right by eye, being where
# the false-positive rate first rounds to zero, but it costs 20 points of power
# for nothing. Over 4000 trials per point: 5.0 gives 3.65% false positives (95%
# upper bound 4.28%) at 58.1% power, against 0.4% and 38.6% at 6.0. A gate
# tightened past its target is not safer, only deafer.
#
# Read the power figure before trusting any suggestion this scan makes: at
# corpus sizes the engine actually sees it misses roughly two drivers in five.
# That is an argument for the epsilon-machine criterion, not for loosening this.
MIN_EFFECTIVE_SAMPLE = 5.0
# Reported as a measured cross-check on the MDL gate, not gated on.
PERMUTATIONS = 2000
SIGNIFICANCE = 0.05
PERMUTATION_SEED = 20260817

# Stage 7: a topic needs this many surviving claims to be worth drafting.
NEW_HYPOTHESIS_MIN_CLAIMS = 3
NEW_HYPOTHESIS_MARKER = "NEW HYPOTHESIS"


# ---------------------------------------------------------------------------
# small utilities
# ---------------------------------------------------------------------------

def read_jsonl(path) -> List[dict]:
    """Read a JSON-lines file; a missing file is an empty log, not an error."""
    path = Path(path)
    if not path.exists():
        return []
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            rows.append(json.loads(line))
    return rows


def append_jsonl(path, rows: Iterable[dict]) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, sort_keys=True) + "\n")


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug or "topic"


def _digest(*parts: str) -> str:
    return hashlib.sha256("|".join(parts).encode("utf-8")).hexdigest()


def pearson(x: Sequence[float], y: Sequence[float]) -> float:
    """Pearson r, the same formulation modules/hnd.py uses. 0.0 when undefined."""
    if len(x) != len(y) or len(x) < 2:
        return 0.0
    n = len(x)
    sum_x, sum_y = sum(x), sum(y)
    sum_x2 = sum(v * v for v in x)
    sum_y2 = sum(v * v for v in y)
    sum_xy = sum(a * b for a, b in zip(x, y))
    numerator = n * sum_xy - sum_x * sum_y
    denominator = ((n * sum_x2 - sum_x ** 2) * (n * sum_y2 - sum_y ** 2)) ** 0.5
    if denominator == 0:
        return 0.0
    return numerator / denominator


def parse_date(value: str) -> Optional[date]:
    """Parse the date formats the three APIs hand back. None when unparseable."""
    if not value:
        return None
    text = str(value)[:10]
    for fmt, width in (("%Y-%m-%d", 10), ("%Y-%m", 7), ("%Y", 4)):
        try:
            return datetime.strptime(text[:width], fmt).date()
        except ValueError:
            continue
    return None


# ---------------------------------------------------------------------------
# findings
# ---------------------------------------------------------------------------

@dataclass
class Finding:
    """One scholarly record, from one source, for one topic."""

    source: str
    title: str
    url: str
    date: str
    topic: str
    abstract: str = ""

    @property
    def hash(self) -> str:
        """Dedup key. Title and url are what identify a record across runs."""
        return _digest(self.source, self.title, self.url)

    def to_dict(self) -> dict:
        row = {"source": self.source, "title": self.title, "url": self.url,
               "date": self.date, "topic": self.topic, "abstract": self.abstract}
        row["hash"] = self.hash
        return row

    @classmethod
    def from_dict(cls, row: dict) -> "Finding":
        return cls(source=row.get("source", ""), title=row.get("title", ""),
                   url=row.get("url", ""), date=row.get("date", ""),
                   topic=row.get("topic", ""), abstract=row.get("abstract", ""))


# ---------------------------------------------------------------------------
# claims
# ---------------------------------------------------------------------------

@dataclass
class Claim(_RepoClaim):
    """A repo Claim that remembers where it came from and what tested it.

    `id` is derived once from the claim's opening content and then stays put --
    reformulation rewrites the text but must not change the claim's identity,
    or its track record would silently fork.

    Two tallies, kept apart because they are different kinds of evidence:

    `passed` / `failed` hold stage 4's word-count votes: how often another
    abstract's wording leans for or against this claim. `vote` writes them.
    They steer `confidence`, `beta_confidence`, the gap register and the
    hidden-variable scan, and they never decide `status`. The names are the
    ones the saved tree has always used, so old rows load unchanged.

    `measured_passed` / `measured_failed` hold outcomes of the claim's own
    falsification condition. `test` writes them, and so does the inherited
    `evaluate`. Only these move `status`; a claim without any is "untested",
    whatever its votes say. No stage of the engine measures anything yet.
    """

    source_url: Optional[str] = None
    id: str = ""
    tested_against: List[str] = field(default_factory=list)
    measured_passed: int = 0
    measured_failed: int = 0

    def __post_init__(self) -> None:
        if not self.id:
            scope = json.dumps(self.scope or {}, sort_keys=True)
            self.id = _digest(self.text, self.falsification, scope)[:16]

    @property
    def topic(self) -> str:
        return (self.scope or {}).get("topic", "unscoped")

    def vote(self, leans_for: bool) -> bool:
        """Record one word-count vote: a hint, never a test outcome."""
        return super().test(leans_for)

    def test(self, outcome: bool) -> bool:
        """Record one measured outcome of the falsification condition."""
        if outcome:
            self.measured_passed += 1
        else:
            self.measured_failed += 1
        return outcome

    @property
    def measured(self) -> bool:
        return self.measured_passed + self.measured_failed > 0

    @property
    def status(self) -> str:
        """The repo's own status rule, read over measurements alone."""
        if not self.measured:
            return "untested"
        return _RepoClaim(self.text, self.falsification,
                          passed=self.measured_passed,
                          failed=self.measured_failed).status

    def reformulate(self, text: Optional[str] = None,
                    falsification: Optional[str] = None) -> bool:
        """Restating a claim resets both tallies, as the repo rule does."""
        self.measured_passed = 0
        self.measured_failed = 0
        return super().reformulate(text=text, falsification=falsification)

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "text": self.text,
            "falsification": self.falsification,
            "confidence": self.confidence,
            "passed": self.passed,
            "failed": self.failed,
            "measured_passed": self.measured_passed,
            "measured_failed": self.measured_failed,
            "scope": self.scope,
            "reference_class": self.reference_class,
            "reformulation_count": self.reformulation_count,
            "meta_flags": list(self.meta_flags),
            "source_url": self.source_url,
            "tested_against": list(self.tested_against),
            "status": self.status,
            "beta_confidence": round(self.beta_confidence, 4),
        }

    @classmethod
    def from_dict(cls, row: dict) -> "Claim":
        return cls(
            text=row["text"],
            falsification=row.get("falsification", ""),
            confidence=row.get("confidence", 0.5),
            passed=row.get("passed", 0),
            failed=row.get("failed", 0),
            measured_passed=row.get("measured_passed", 0),
            measured_failed=row.get("measured_failed", 0),
            scope=row.get("scope"),
            reference_class=row.get("reference_class"),
            reformulation_count=row.get("reformulation_count", 0),
            meta_flags=list(row.get("meta_flags", [])),
            source_url=row.get("source_url"),
            id=row.get("id", ""),
            tested_against=list(row.get("tested_against", [])),
        )


class DependencyTree:
    """Claim registry for the engine, backed by the repo's dependency tree.

    `claims` is the engine's flat id -> Claim index; `tree` is the repo
    `DependencyTree` the claims are actually staked in, one concept node per
    topic, so confidence propagation and the revolutionary-claim flag come from
    the repo's machinery rather than a reimplementation of it.
    """

    def __init__(self) -> None:
        self.claims: Dict[str, Claim] = {}
        self.tree = _RepoTree()

    def add_claim(self, claim: Claim) -> Claim:
        self.claims[claim.id] = claim
        self.tree.add_claim(claim.topic, claim)
        return claim

    def remove(self, claim: Claim) -> None:
        self.claims.pop(claim.id, None)
        node = self.tree.nodes.get(claim.topic)
        if node is not None:
            node.claims = [c for c in node.claims if getattr(c, "id", None) != claim.id]

    def by_topic(self) -> Dict[str, List[Claim]]:
        grouped: Dict[str, List[Claim]] = {}
        for claim in self.claims.values():
            grouped.setdefault(claim.topic, []).append(claim)
        return grouped

    def propagate(self) -> None:
        self.tree.propagate_confidence()


def save_tree(tree: DependencyTree, path) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {"saved_at": datetime.now().isoformat(timespec="seconds"),
               "claims": [c.to_dict() for c in tree.claims.values()]}
    path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")


def load_tree(path) -> DependencyTree:
    """Reload the persisted tree; a missing file just means a fresh start."""
    tree = DependencyTree()
    path = Path(path)
    if not path.exists():
        return tree
    payload = json.loads(path.read_text(encoding="utf-8"))
    for row in payload.get("claims", []):
        tree.add_claim(Claim.from_dict(row))
    return tree


# ---------------------------------------------------------------------------
# text heuristics
# ---------------------------------------------------------------------------

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "has",
    "have", "in", "is", "it", "its", "of", "on", "or", "our", "that", "the",
    "their", "there", "these", "this", "to", "was", "we", "were", "when",
    "which", "with", "results", "result", "study", "paper", "show", "shows",
    "showed", "using", "used", "can", "may", "also", "than", "then", "they",
}

HEDGE_MARKERS = (
    "might", "perhaps", "may remain", "could perhaps", "in some sense",
    "we believe", "elusive", "do not commit", "arguably", "conceivably",
    "it is possible that", "seems to suggest",
)

CORROBORATION_MARKERS = (
    "confirm", "confirms", "confirmed", "validate", "validates", "validating",
    "replicate", "replicates", "replicated", "replication", "corroborate",
    "corroborates", "consistent", "reproduce", "reproduces", "reproducible",
    "support", "supports",
)

CONTRADICTION_MARKERS = (
    "fail", "fails", "failed", "cannot", "no effect", "does not", "do not",
    "contradict", "contradicts", "refute", "refutes", "underperform",
    "underperforms", "inconsistent", "unreliable", "not reproducible",
)

# Shared-subject information required before one abstract may testify about
# another, in bits (see `idf_map`). Calibrated in `calibrate_corroboration`
# against the same-topic / cross-topic discrimination the gate exists to make;
# `--calibrate-oracle` reprints that curve.
MIN_SUBJECT_BITS = 10.0

# A measurable anchor: a number, a percentage, or an explicit inequality. A
# claim without one has nothing a replication could disagree with.
MEASURABLE = re.compile(r"(\d+(?:\.\d+)?\s*%|\b\d+(?:\.\d+)?\b|[<>≥≤]=?)")

# Not every number in an abstract is a result. A citation year, a dataset
# version and a named component are identifiers: they point at a thing rather
# than measuring one, and "fails to reproduce the stated 2013 result" asks a
# replication to disagree with a bibliography. These two patterns find the
# numbers that cannot be results, so `result_anchor` can decline them.
_YEAR = re.compile(r"^(1[89]\d{2}|20\d{2}|2100)$")
# A number bound to a name: "SQuAD 2.0", "System 1", "GPT-4", "OOD@10",
# "Figure 3". The giveaway is the token immediately before it -- a proper noun,
# an acronym, or an @ -- rather than a measuring word.
_IDENTIFIER_CONTEXT = re.compile(
    r"(?:[@#]|\b(?:[A-Z][A-Za-z]*[A-Z0-9][A-Za-z0-9]*|[A-Z][a-z]+|v|version|"
    r"phase|stage|step|section|figure|table|chapter|appendix|type|level|"
    r"system|class|part|task|round)\s*[-–]?\s*)$")

# Words that mark a number as a measurement of an outcome. A number sitting
# near one of these is reporting something a replication could miss.
RESULT_CONTEXT = (
    "accuracy", "error", "rate", "improve", "improvement", "improves",
    "reduce", "reduction", "reduces", "gain", "increase", "decrease",
    "outperform", "outperforms", "score", "precision", "recall", "f1",
    "auc", "map", "bleu", "rouge", "perplexity", "loss", "speedup",
    "faster", "slower", "higher", "lower", "points", "percentage",
    "percent", "success", "failure", "correlation", "significance",
    "confidence", "interval", "margin", "average", "mean", "median",
    "achieves", "achieve", "achieved", "reaches", "yields", "drops",
    "rises", "falls", "boosts", "cuts", "times", "fold", "x",
)


def _tokens(text: str) -> set:
    """Content words, crudely singularised so 'agent'/'agents' match."""
    words = re.findall(r"[a-z0-9]+", text.lower())
    out = set()
    for word in words:
        if word in STOPWORDS or len(word) < 3:
            continue
        if len(word) > 3 and word.endswith("s") and not word.endswith("ss"):
            word = word[:-1]
        out.add(word)
    return out


def _count_markers(text: str, markers: Sequence[str]) -> int:
    lowered = text.lower()
    return sum(lowered.count(marker) for marker in markers)


_CLAIM_PREFIX = re.compile(r"^on topic\s+(.*?),\s", re.IGNORECASE)


def _subject_tokens(claim_text: str, topic: Optional[str] = None) -> set:
    """The tokens that are *this claim's own*, not its topic's.

    Every claim staked on a topic was retrieved by queries built from that
    topic's words, and `distill_claim` writes the topic name into the claim
    text as well. So topic tokens are shared by construction: matching on them
    tests membership in a search result, not agreement about anything. They are
    removed here so the overlap that remains is the claim's actual subject.
    """
    text = claim_text or ""
    if topic is None:
        match = _CLAIM_PREFIX.match(text.strip())
        topic = match.group(1) if match else ""
    return _tokens(text) - _tokens(topic or "")


def idf_map(documents: Sequence[str]) -> Dict[str, float]:
    """Information content of each token, in bits, over `documents`.

    A word appearing in every abstract on a topic distinguishes nothing: two
    papers sharing it are not thereby about the same thing. "Residual" is the
    live example -- it is in the topic name, so it links a transformer paper to
    a protein-design paper to a confounder paper, all of which the unweighted
    gate scored as mutual corroboration. Weighting overlap by log2(N/df) prices
    each shared word by how much it actually narrows the field.
    """
    total = len(documents) or 1
    freq: Dict[str, int] = {}
    for doc in documents:
        for token in _tokens(doc):
            freq[token] = freq.get(token, 0) + 1
    return {token: log2(total / (1 + df)) for token, df in freq.items()}


def _sentences(text: str) -> List[str]:
    parts = re.split(r"(?<=[.!?])\s+", " ".join((text or "").split()))
    return [p for p in parts if p]


def shared_subject(claim_text: str, other_text: str,
                   topic: Optional[str] = None) -> set:
    """Tokens the two texts genuinely share, topic words excluded."""
    return _subject_tokens(claim_text, topic) & _tokens(other_text)


def corroboration(claim_text: str, other_text: str, min_overlap: int = 2,
                  idf: Optional[Dict[str, float]] = None,
                  topic: Optional[str] = None,
                  min_bits: float = MIN_SUBJECT_BITS) -> int:
    """Does `other_text` corroborate (+1), contradict (-1), or ignore (0) the claim?

    Two gates, and the claim has to survive both *as a claim* -- the earlier
    version's verdict was a pure function of `other_text`, so on the live
    corpus all 52 abstracts that spoke handed the identical verdict to every
    claim they were paired with, and every claim on a topic converged to the
    same score. The claim now enters the decision twice over.

    First relevance: the shared tokens must be the claim's own subject rather
    than its topic's vocabulary, and must carry `min_bits` of information
    (`idf`), so agreement on a word common to the whole topic buys nothing.

    Then polarity, read *only in the sentences of `other_text` that discuss the
    shared subject*. Counting markers across the whole abstract measured how
    positively that paper was written, which is a fact about its prose. Equal
    counts still return 0: agreement with no explicit signal is not
    replication, and this oracle remains weak evidence by design.
    """
    shared = shared_subject(claim_text, other_text, topic)
    if len(shared) < min_overlap:
        return 0
    if idf is not None:
        bits = sum(idf.get(token, 0.0) for token in shared)
        if bits < min_bits:
            return 0

    relevant = [s for s in _sentences(other_text) if _tokens(s) & shared]
    if not relevant:
        return 0
    context = " ".join(relevant)
    positive = _count_markers(context, CORROBORATION_MARKERS)
    negative = _count_markers(context, CONTRADICTION_MARKERS)
    if negative > positive:
        return -1
    if positive > negative:
        return 1
    return 0


# Suffixes stripped when matching topic *phrases*, so that "hidden confounding"
# and "hidden confounders" are the same phrase. Deliberately separate from
# `_tokens`, which stage 4 is calibrated against: widening that tokenizer would
# move every measured number in `calibrate_corroboration` at the same time.
_PHRASE_SUFFIXES = ("ational", "ation", "ising", "izing", "ing", "edly",
                    "ers", "er", "ed", "ion", "s")


def _phrase_stem(word: str) -> str:
    for suffix in _PHRASE_SUFFIXES:
        if word.endswith(suffix) and len(word) - len(suffix) >= 4:
            return word[:-len(suffix)]
    return word


def _phrase_tokens(text: str) -> List[str]:
    words = re.findall(r"[a-z0-9]+", (text or "").lower())
    return [_phrase_stem(w) for w in words
            if w not in STOPWORDS and len(w) > 2]


def _bigrams(text: str) -> set:
    tokens = _phrase_tokens(text)
    return set(zip(tokens, tokens[1:]))


def topic_phrases(name: str, queries: Iterable[str] = ()) -> set:
    """The adjacent word pairs that mark membership in a topic."""
    phrases = _bigrams(name)
    for query in queries:
        phrases |= _bigrams(query)
    return phrases


def in_scope(finding_text: str, phrases: Iterable[Tuple[str, str]]) -> bool:
    """Is this finding about the topic it was filed under?

    A search API returns what matches a string, not what belongs to a subject.
    The query "causal discovery latent variables time series" retrieved three de
    novo protein-binder papers on the strength of *latent* (a product name,
    Latent-X) and *discovery* (drug discovery), and they were staked as claims
    about hidden-variable detection, where they became the topic's three
    highest-confidence claims.

    Staking and testing cannot undo that, which is why the gate has to sit
    here. The design leans on stage 4 to catch a bad claim, and stage 4 can
    only refute one that something argues *against*: those three papers are a
    mutually consistent cluster, so they corroborate each other honestly and
    climb together. Off-topic evidence is not refuted by more of itself.

    Single words cannot make this call at any threshold -- measured on the live
    corpus, the three leaks carry more topic vocabulary (9.15 bits) than
    genuinely on-topic work like "Discovery of Causal Additive Models in the
    Presence of Unobserved Variables" (8.13). Requiring an adjacent pair is
    what separates the technical phrase from the coincidence: "causal
    discovery" is a subject, "causal" plus "drug discovery" is a collision.

    The cost is real and one-directional: a paper whose vocabulary never lands
    adjacent is refused, and on the live corpus that wrongly exiles a few
    (notably "Hallucination, abstention, and computable inseparability", whose
    topic query is a keyword bag rather than a phrase). Refusals are logged to
    the unknown journal, not dropped, because under-inclusion leaves a record a
    reader can overturn while over-inclusion silently rewrites the drafts.
    """
    return bool(_bigrams(finding_text) & set(phrases))


def result_anchor(body: str) -> str:
    """The number in `body` a replication could actually miss, or "".

    `MEASURABLE.findall(...)[0]` took the first number anywhere in the
    abstract, which on the live corpus produced falsification conditions
    reading "fails to reproduce the stated 2013 result" (a citation year),
    "the stated 1951 result" (Shannon's experiment), "the stated 2.0 result"
    (SQuAD 2.0) and "the stated 10 result" (the @10 of an OOD@10 metric). None
    of those is a result. An identifier names a thing; only a measurement has
    a value a replication can fail to reproduce.

    Preference order: a percentage, then a number standing near a word that
    marks it as an outcome, and nothing otherwise -- an abstract whose only
    numbers are identifiers has staked no quantity, which is the unknown
    journal's business rather than the tree's.
    """
    text = body or ""
    candidates = []
    for match in MEASURABLE.finditer(text):
        raw = match.group(0).strip()
        bare = raw.rstrip("%").strip()
        before = text[max(0, match.start() - 24):match.start()]
        after = text[match.end():match.end() + 40]
        if _YEAR.match(bare):
            continue
        if _IDENTIFIER_CONTEXT.search(before):
            continue
        window = f"{before} {after}".lower()
        near_result = any(word in window for word in RESULT_CONTEXT)
        if raw.endswith("%"):
            rank = 0
        elif near_result:
            rank = 1
        else:
            continue
        candidates.append((rank, match.start(), raw))
    if not candidates:
        return ""
    candidates.sort()
    return candidates[0][2]


def first_sentence(text: str, limit: int = 320) -> str:
    text = " ".join((text or "").split())
    if not text:
        return ""
    match = re.search(r"(?<=[.!?])\s", text)
    sentence = text[:match.start() + 1] if match else text
    return sentence[:limit].strip()


def distill_claim(finding: Finding) -> Tuple[str, str, str]:
    """Turn a finding into (claim text, falsification condition, reference class).

    Template-distilled, per the design doc's stated limitation. The one piece of
    judgement is the falsification condition: it is built from the measurable
    anchor in the abstract, and when there is no anchor -- or the abstract is
    hedged past the point of commitment -- it comes back empty, which
    `classify_falsifiability` reads as unfalsifiable and routes to the unknown
    journal rather than the tree.
    """
    claim_text = (f"On topic {finding.topic}, {finding.title} reports: "
                  f"{first_sentence(finding.abstract) or 'no abstract available'}")
    reference_class = f"{finding.source} records on '{finding.topic}'"

    body = finding.abstract or ""
    quantity = result_anchor(body)
    hedges = _count_markers(body, HEDGE_MARKERS)

    if not body:
        # Nothing was reported, so there is nothing to stake.
        return claim_text, "", reference_class
    if hedges >= 2:
        # Hedged past commitment: the text states no condition it would fail.
        return claim_text, "", reference_class

    if quantity:
        falsification = (f"An independent source on '{finding.topic}' reports "
                         f"the opposite effect, or fails to reproduce the "
                         f"stated {quantity} result")
    else:
        # A measurable anchor is a *label on the claim's sharpness*, not a
        # licence to enter the tree. It used to be the gate, on the reasoning
        # that "a claim without one has nothing a replication could disagree
        # with" -- but stage 4 never reads `falsification` at all. It tests
        # `claim.text` against other abstracts, so the gate partitioned claims
        # on a variable the only available oracle is blind to.
        #
        # Measured on the live corpus: of 64 in-scope findings the rule
        # admitted 14 and refused 50, and at matched test counts the two kinds
        # accrue information indistinguishably (mean |beta - 0.5| 0.105 against
        # 0.121, paired difference -0.017 +/- 0.077). The refused 50 are not
        # inert -- 88% of them draw at least one verdict. What the rule bought
        # was 8 percentage anchors; what it cost was the theory literature this
        # repo is actually about (epsilon-machine reconstruction, hidden
        # confounding under multiple environments) and, with it, stage 6: two
        # of four topics could not reach the calibrated n_eff floor of 5.0 at
        # all, reading 0.00 and 1.00 against it.
        #
        # So the anchor is kept where it exists, because a stated quantity is
        # a sharper thing to disagree with, and its absence is no longer a
        # refusal. Theory papers state conditions rather than numbers, and
        # `grounding.core.epistemics` has always accepted a non-trivial
        # textual condition; this engine was narrower than its own framework.
        falsification = (f"An independent source on '{finding.topic}' reports "
                         f"the stated mechanism does not hold under the "
                         f"conditions claimed for it, or obtains it only by "
                         f"assuming what it set out to establish")
    return claim_text, falsification, reference_class


# ---------------------------------------------------------------------------
# stage 1 — explore
# ---------------------------------------------------------------------------

def _request_headers(url: str) -> Dict[str, str]:
    """User-Agent always; the Semantic Scholar key only to its own host."""
    headers = {"User-Agent": USER_AGENT}
    key = os.environ.get(S2_API_KEY_ENV, "").strip()
    if key and urllib.parse.urlsplit(url).hostname == S2_HOST:
        headers["x-api-key"] = key
    return headers


def _retry_wait(exc: urllib.error.HTTPError, default: float) -> float:
    """Honour a numeric Retry-After header, capped; otherwise the schedule."""
    raw = (exc.headers.get("Retry-After") if exc.headers is not None else None) or ""
    try:
        wait = float(raw)
    except ValueError:
        return default
    return max(0.0, min(wait, RETRY_AFTER_CAP))


def _fetch(url: str, backoff: Sequence[float] = RETRY_BACKOFF,
           sleep=time.sleep) -> Optional[bytes]:
    """One network read with bounded retries. Every failure is logged and the
    run continues; a transient status (429, 5xx) is retried on the backoff
    schedule, anything else is final."""
    for attempt in range(len(backoff) + 1):
        request = urllib.request.Request(url, headers=_request_headers(url))
        try:
            with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
                return response.read()
        except urllib.error.HTTPError as exc:
            if exc.code in RETRY_STATUSES and attempt < len(backoff):
                wait = _retry_wait(exc, backoff[attempt])
                print(f"  ~ HTTP {exc.code}, retry {attempt + 1}/{len(backoff)} "
                      f"in {wait:.0f}s: {url}", file=sys.stderr)
                sleep(wait)
                continue
            print(f"  ! fetch failed ({exc}): {url}", file=sys.stderr)
            return None
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            print(f"  ! fetch failed ({exc}): {url}", file=sys.stderr)
            return None
    return None  # pragma: no cover - loop always returns


def fetch_arxiv(query: str, topic: str, limit: int) -> List[Finding]:
    url = ("http://export.arxiv.org/api/query?"
           + urllib.parse.urlencode({"search_query": f"all:{query}",
                                     "start": 0, "max_results": limit}))
    raw = _fetch(url)
    if not raw:
        return []
    ns = {"atom": "http://www.w3.org/2005/Atom"}
    try:
        root = ElementTree.fromstring(raw)
    except ElementTree.ParseError as exc:
        print(f"  ! arxiv parse failed: {exc}", file=sys.stderr)
        return []
    findings = []
    for entry in root.findall("atom:entry", ns):
        title = (entry.findtext("atom:title", "", ns) or "").strip()
        summary = (entry.findtext("atom:summary", "", ns) or "").strip()
        link = (entry.findtext("atom:id", "", ns) or "").strip()
        published = (entry.findtext("atom:published", "", ns) or "")[:10]
        if title:
            findings.append(Finding("arxiv", " ".join(title.split()), link,
                                    published, topic, " ".join(summary.split())))
    return findings


def fetch_semantic_scholar(query: str, topic: str, limit: int) -> List[Finding]:
    url = ("https://api.semanticscholar.org/graph/v1/paper/search?"
           + urllib.parse.urlencode({"query": query, "limit": limit,
                                     "fields": "title,abstract,url,year"}))
    raw = _fetch(url)
    if not raw:
        return []
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError as exc:
        print(f"  ! semantic_scholar parse failed: {exc}", file=sys.stderr)
        return []
    findings = []
    for paper in payload.get("data", []) or []:
        title = (paper.get("title") or "").strip()
        if not title:
            continue
        year = paper.get("year")
        findings.append(Finding("semantic_scholar", title,
                                paper.get("url") or "",
                                f"{year}-01-01" if year else "",
                                topic, (paper.get("abstract") or "").strip()))
    return findings


def fetch_crossref(query: str, topic: str, limit: int) -> List[Finding]:
    url = ("https://api.crossref.org/works?"
           + urllib.parse.urlencode({"query": query, "rows": limit}))
    raw = _fetch(url)
    if not raw:
        return []
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError as exc:
        print(f"  ! crossref parse failed: {exc}", file=sys.stderr)
        return []
    findings = []
    for item in payload.get("message", {}).get("items", []) or []:
        titles = item.get("title") or []
        if not titles:
            continue
        parts = (item.get("issued", {}).get("date-parts") or [[]])[0]
        issued = "-".join(f"{p:02d}" if i else str(p) for i, p in enumerate(parts))
        abstract = re.sub(r"<[^>]+>", " ", item.get("abstract") or "")
        findings.append(Finding("crossref", " ".join(titles[0].split()),
                                item.get("URL") or "", issued, topic,
                                " ".join(abstract.split())))
    return findings


FETCHERS = {
    "arxiv": fetch_arxiv,
    "semantic_scholar": fetch_semantic_scholar,
    "crossref": fetch_crossref,
}


def stage_explore(topics: List[dict], max_per_topic: int = 10,
                  dry_run: bool = False, sample_path=None,
                  sleep: float = DEFAULT_SLEEP) -> List[Finding]:
    """Collect findings for every topic. Offline in dry-run mode."""
    if dry_run:
        return _load_sample(topics, max_per_topic, sample_path)

    findings: List[Finding] = []
    for topic in topics:
        name = topic["name"]
        for query in topic.get("queries", []):
            for source in topic.get("sources", []):
                fetcher = FETCHERS.get(source)
                if fetcher is None:
                    print(f"  ! unknown source {source!r}, skipping", file=sys.stderr)
                    continue
                got = fetcher(query, name, max_per_topic)
                print(f"  {source:17} {len(got):3d} for {query!r}")
                findings.extend(got)
                if sleep:
                    time.sleep(sleep)
    return findings


def _load_sample(topics: List[dict], max_per_topic: int, sample_path) -> List[Finding]:
    path = Path(sample_path or REPO_ROOT / "scripts" / "sample_findings.json")
    rows = json.loads(path.read_text(encoding="utf-8"))
    wanted = {t["name"] for t in topics}
    per_topic: Dict[str, int] = {}
    findings = []
    for row in rows:
        finding = Finding.from_dict(row)
        if wanted and finding.topic not in wanted:
            continue
        if per_topic.get(finding.topic, 0) >= max_per_topic:
            continue
        per_topic[finding.topic] = per_topic.get(finding.topic, 0) + 1
        findings.append(finding)
    return findings


# ---------------------------------------------------------------------------
# stage 2 — log
# ---------------------------------------------------------------------------

def stage_log(findings: List[Finding], log_path) -> Tuple[List[Finding], int]:
    """Append unseen findings to the log. Returns (new findings, skipped count)."""
    log_path = Path(log_path)
    seen = {row.get("hash") for row in read_jsonl(log_path)}
    new, skipped = [], 0
    for finding in findings:
        if finding.hash in seen:
            skipped += 1
            continue
        seen.add(finding.hash)
        new.append(finding)
    if new:
        append_jsonl(log_path, [f.to_dict() for f in new])
        _remember(new, log_path.parent / "episodic_memory.json")
    return new, skipped


def _remember(findings: List[Finding], memory_path: Path) -> None:
    """Persist findings as episodic memory events.

    The repo's EpisodicMemory is an in-process deque, so it cannot carry state
    between weekly runs on a fresh runner; the JSON index is what actually
    persists. When the class is importable it still runs, so the engine's
    memories are shaped exactly like the agents'.
    """
    events = []
    if memory_path.exists():
        try:
            events = json.loads(memory_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            events = []

    memory = EpisodicMemory() if EpisodicMemory is not None else None
    for finding in findings:
        content = f"[{finding.source}] {finding.title}"
        if memory is not None:
            memory.add("engine", content, tags=["finding", finding.topic])
        events.append({"speaker": "engine", "content": content,
                       "tags": ["finding", finding.topic],
                       "url": finding.url, "date": finding.date})

    memory_path.parent.mkdir(parents=True, exist_ok=True)
    memory_path.write_text(json.dumps(events[-2000:], indent=2), encoding="utf-8")


# ---------------------------------------------------------------------------
# stage 3 — claim
# ---------------------------------------------------------------------------

def stage_rescope(tree: DependencyTree, scope_phrases: Dict[str, set],
                  findings: Sequence[dict], unknown_path) -> int:
    """Apply the current scope gate to claims staked under an older one.

    The tree is persisted and reloaded every run, so a gate added at stake time
    is prospective only: it never sees the claims already in the file. On the
    first live run after `in_scope` shipped, the drafts still opened with
    transformer residual gating at 0.88 and three de novo protein-binder papers
    at 0.78, because those were staked the week before and simply reloaded.
    A filter that cannot reach the existing contamination has not cleaned
    anything a reader will see.

    Scope is re-tested against the finding's **full abstract**, rejoined from
    the log by url. A persisted claim keeps only the title and first sentence,
    which is strictly less than the stake-time gate reads, and judging old
    claims on less evidence than new ones would retire work for having been
    stored rather than for being off-topic -- it drops "The Computational
    Structure of Spike Trains", which belongs.

    Retired claims are appended to the unknown journal and removed from the
    tree, never deleted: the record that the engine once staked them, and what
    they accrued, is the part a reader needs to judge the log.
    """
    if not scope_phrases:
        return 0
    by_url = {r["url"]: r for r in findings if r.get("url")}
    retired: List[dict] = []

    for claim in list(tree.claims.values()):
        phrases = scope_phrases.get(claim.topic)
        if not phrases:
            continue
        finding = by_url.get(claim.source_url or "")
        if finding:
            subject = f"{finding.get('title', '')} {finding.get('abstract') or ''}"
        else:
            # No finding to rejoin -- fall back to the claim's own text, minus
            # the "On topic X," prefix, which embeds the topic's own phrases
            # and would otherwise pass everything by construction.
            subject = _CLAIM_PREFIX.sub("", claim.text.strip())
        if in_scope(subject, phrases):
            continue
        retired.append({
            "flag": "off-scope",
            "topic": claim.topic,
            "text": claim.text,
            "reason": ("retired by a scope gate added after it was staked; "
                       "carries no phrase from the topic it was filed under"),
            "source": (claim.scope or {}).get("source", ""),
            "url": claim.source_url or "",
            "standing_record": {"passed": claim.passed, "failed": claim.failed,
                                "measured_passed": claim.measured_passed,
                                "measured_failed": claim.measured_failed,
                                "beta_confidence": claim.beta_confidence},
            "logged_at": datetime.now().isoformat(timespec="seconds"),
        })
        tree.remove(claim)

    if retired:
        append_jsonl(unknown_path, retired)
    return len(retired)


def stage_claim(findings: List[Finding], tree: DependencyTree,
                unknown_path,
                scope_phrases: Optional[Dict[str, set]] = None,
                ) -> Tuple[List[Claim], int]:
    """Distil findings into claims; route the unstakeable ones aside.

    Two ways to miss. A finding outside the scope it was filed under is
    refused first, because a claim staked on the wrong topic is not a weak
    claim but a mis-scoped one, and stage 4 cannot correct it (see
    `in_scope`). Then the unfalsifiable ones.

    Both are preserved in the unknown journal, never dropped: a mystery is not
    a refutation, and neither is a filing error.
    """
    made: List[Claim] = []
    unknown_rows: List[dict] = []

    for finding in findings:
        if scope_phrases:
            phrases = scope_phrases.get(finding.topic)
            haystack = f"{finding.title} {finding.abstract or ''}"
            if phrases and not in_scope(haystack, phrases):
                unknown_rows.append({
                    "flag": "off-scope",
                    "topic": finding.topic,
                    "text": finding.title,
                    "reason": ("retrieved by keyword match but carries no "
                               "phrase from the topic it was filed under"),
                    "source": finding.source,
                    "url": finding.url,
                    "logged_at": datetime.now().isoformat(timespec="seconds"),
                })
                continue
        text, falsification, reference_class = distill_claim(finding)
        claim = Claim(
            text=text,
            falsification=falsification,
            scope={"topic": finding.topic, "source": finding.source,
                   "date": finding.date},
            reference_class=reference_class,
            source_url=finding.url,
        )
        if classify_falsifiability(claim) == "unfalsifiable":
            unknown_rows.append({
                "flag": "unfalsifiable",
                "topic": finding.topic,
                "text": text,
                "reason": "no measurable falsification condition in the abstract",
                "source": finding.source,
                "url": finding.url,
                "logged_at": datetime.now().isoformat(timespec="seconds"),
            })
            continue
        tree.add_claim(claim)
        made.append(claim)

    if unknown_rows:
        append_jsonl(unknown_path, unknown_rows)
    stage_claim.last_breakdown = Counter(row["flag"] for row in unknown_rows)
    return made, len(unknown_rows)


# ---------------------------------------------------------------------------
# stage 4 — test
# ---------------------------------------------------------------------------

def stage_test(tree: DependencyTree, findings: Sequence) -> Dict[str, int]:
    """Collect word-count votes from every *other* source on the same topic.

    With no world to poke, cross-reading abstracts is the only oracle
    available: one whose wording leans for the claim raises its confidence,
    one that leans against lowers it. That is a hint about where to look, not
    a test of the falsification condition, so it goes in through `Claim.vote`
    and cannot change the claim's status. Each (claim, finding) pair is used
    once and remembered, so re-running the engine on the same corpus does not
    re-litigate settled evidence.
    """
    rows = [f if isinstance(f, dict) else f.to_dict() for f in findings]
    stats = {"passed": 0, "failed": 0, "skipped": 0}
    # Information content is a property of the corpus, so it is measured once
    # per run over every abstract the engine holds -- not per topic, or a word
    # ubiquitous inside one topic would look rare and score as strong evidence.
    idf = idf_map([r.get("abstract", "") or "" for r in rows])

    for claim in tree.claims.values():
        for row in rows:
            if row.get("topic") != claim.topic:
                continue
            if row.get("url") and row.get("url") == claim.source_url:
                continue  # a paper cannot corroborate itself
            key = row.get("hash") or _digest(row.get("source", ""),
                                             row.get("title", ""),
                                             row.get("url", ""))
            if key in claim.tested_against:
                continue
            verdict = corroboration(claim.text, row.get("abstract", "") or "",
                                    idf=idf, topic=claim.topic)
            if verdict == 0:
                stats["skipped"] += 1
                continue
            claim.tested_against.append(key)
            claim.vote(verdict > 0)
            stats["passed" if verdict > 0 else "failed"] += 1
    return stats


# ---------------------------------------------------------------------------
# stage 5 — modify
# ---------------------------------------------------------------------------

def stage_modify(tree: DependencyTree, unknown_path, reform_path) -> Dict[str, int]:
    """Reformulate falsified claims, and escape-hatch the serial offenders.

    A falsified claim gets one narrowed restatement per run. The third
    reformulation is the tell -- a claim being endlessly patched to survive is
    not being tested -- so it leaves the tree for the unknown journal.

    "Falsified" means measured (see `Claim.status`). Word-count votes used to
    trigger this stage: three abstracts leaning against a claim reset it, and
    three resets dropped it, with nothing ever measured.
    """
    stats = {"reformulated": 0, "escape_hatched": 0}
    reform_rows: List[dict] = []
    unknown_rows: List[dict] = []

    for claim in list(tree.claims.values()):
        if claim.status != "falsified":
            continue

        restriction = f"restricted after failure #{claim.reformulation_count + 1}"
        scope = dict(claim.scope or {})
        scope["restrictions"] = list(scope.get("restrictions", [])) + [restriction]
        claim.scope = scope
        claim.reformulate(
            text=f"{claim.text} (scope narrowed: {restriction})",
            falsification=claim.falsification)
        stats["reformulated"] += 1
        reform_rows.append({
            "claim_id": claim.id,
            "reformulation_count": claim.reformulation_count,
            "text": claim.text,
            "topic": claim.topic,
            "logged_at": datetime.now().isoformat(timespec="seconds"),
        })

        if claim.escape_hatch_suspected:
            tree.remove(claim)
            stats["escape_hatched"] += 1
            unknown_rows.append({
                "flag": "escape-hatch",
                "topic": claim.topic,
                "text": claim.text,
                "reason": (f"reformulated {claim.reformulation_count}x without "
                           "surviving a test"),
                "claim_id": claim.id,
                "url": claim.source_url,
                "logged_at": datetime.now().isoformat(timespec="seconds"),
            })

    if reform_rows:
        append_jsonl(reform_path, reform_rows)
    if unknown_rows:
        append_jsonl(unknown_path, unknown_rows)
    return stats


# ---------------------------------------------------------------------------
# stage 6 — hidden variables
# ---------------------------------------------------------------------------

class TimeGrid:
    """Equal-width time buckets shared by the residuals and every candidate.

    The point of the grid is that bucket *i* means the same interval on both
    sides of the correlation. Without it the only thing lining a residual up
    with a candidate value is list position -- claim-stake order against
    chronological order -- and those two orderings are unrelated.
    """

    def __init__(self, start: date, span_days: int, n_buckets: int) -> None:
        self.start = start
        self.span_days = span_days
        self.n_buckets = n_buckets

    @classmethod
    def over(cls, dates: Sequence[date], n_buckets: int) -> Optional["TimeGrid"]:
        if len(dates) < 2 or n_buckets < 2:
            return None
        start, end = min(dates), max(dates)
        span = (end - start).days
        if span <= 0:
            return None
        return cls(start, span, n_buckets)

    def index(self, when: date) -> int:
        offset = (when - self.start).days
        return max(0, min(self.n_buckets - 1,
                          int(offset / self.span_days * self.n_buckets)))

    def bucket(self, dated: Iterable[Tuple[date, Any]]) -> List[List[Any]]:
        out: List[List[Any]] = [[] for _ in range(self.n_buckets)]
        for when, item in dated:
            out[self.index(when)].append(item)
        return out


def candidate_series(rows: List[dict], grid: TimeGrid) -> List[Tuple[str, List[float]]]:
    """Exogenous series the residuals can be correlated against.

    One summary statistic per bucket of `grid`. These stand in for the
    environmental time series modules/hnd.py correlates against.
    """
    dated = [(parse_date(r.get("date", "")), r) for r in rows]
    buckets = grid.bucket((d, r) for d, r in dated if d is not None)
    volume = [float(len(b)) for b in buckets]
    diversity = [float(len({r.get("source", "") for r in b})) for b in buckets]
    return [("findings_volume", volume), ("source_diversity", diversity)]


def beta_precision(passed: int, failed: int) -> float:
    """Inverse variance of a claim's Beta(1+p, 1+f) posterior: its weight.

    Var = theta(1-theta)/(a+b+1), so the precision rises linearly with the
    number of tests behind the claim -- the Fisher information of a binomial
    proportion. This is the whole reason an unweighted mean was wrong: an
    untested claim and a claim tested twenty times to a dead heat both report
    `beta_confidence` 0.5, and only the variance tells them apart (1/12 against
    1/172). Weighting by precision is the minimum-variance combination of
    measurements -- Gauss-Markov -- and it makes an untested claim contribute
    almost nothing without needing a rule that says so.
    """
    a, b = 1 + passed, 1 + failed
    return (a + b) ** 2 * (a + b + 1) / (a * b)


def weighted_pearson(x: Sequence[float], y: Sequence[float],
                     w: Sequence[float]) -> float:
    """Pearson r with per-observation weights. 0.0 when undefined."""
    if not (len(x) == len(y) == len(w)) or len(x) < 2 or sum(w) <= 0:
        return 0.0
    total = sum(w)
    mx = sum(a * wi for a, wi in zip(x, w)) / total
    my = sum(b * wi for b, wi in zip(y, w)) / total
    cov = sum(wi * (a - mx) * (b - my) for a, b, wi in zip(x, y, w))
    vx = sum(wi * (a - mx) ** 2 for a, wi in zip(x, w))
    vy = sum(wi * (b - my) ** 2 for b, wi in zip(y, w))
    denominator = (vx * vy) ** 0.5
    if denominator <= 0:
        return 0.0
    return max(-1.0, min(1.0, cov / denominator))


def weighted_partial(x: Sequence[float], y: Sequence[float], z: Sequence[float],
                     w: Sequence[float]) -> Optional[float]:
    """r(x, y | z): the correlation left once z explains what it can.

    Here z is the clock. Both candidates are functions of elapsed time -- the
    literature thickens -- and so is accumulated evidence, so a raw correlation
    between them is Reichenbach's common cause rather than a driver. Measured on
    the live corpus, `findings_volume` correlates with time at 0.876 on its own.

    Returns None when the candidate is collinear with the clock: there is then
    no variation left to attribute, and "cannot tell" is the honest answer
    rather than a number.
    """
    rxy = weighted_pearson(x, y, w)
    rxz = weighted_pearson(x, z, w)
    ryz = weighted_pearson(y, z, w)
    if abs(rxz) > COLLINEAR_WITH_CLOCK:
        return None
    denominator = ((1 - rxz ** 2) * (1 - ryz ** 2)) ** 0.5
    if denominator < 1e-12:
        return None
    return max(-1.0, min(1.0, (rxy - rxz * ryz) / denominator))


def effective_sample_size(w: Sequence[float]) -> float:
    """Kish's n_eff = (sum w)^2 / sum w^2.

    How many equally-informative observations the weighted set is worth. Seven
    claims of which three were never tested are not seven observations, and the
    description-length gate below is charged against this rather than the raw
    bucket count.
    """
    squares = sum(v * v for v in w)
    return (sum(w) ** 2 / squares) if squares > 0 else 0.0


def description_length_gain(r: Optional[float], n: float, k: int = 1) -> float:
    """Bits saved by keeping a predictor, minus the bits it costs to state it.

    Rissanen's MDL in its Schwarz/BIC form: coding the residual under a linear
    model with correlation r saves -(n/2) log2(1-r^2) bits, and naming the
    parameter costs (k/2) log2(n). Positive means the candidate pays for
    itself. This replaces a 0.05 significance convention with a quantity that
    has units, and it tightens on its own as n falls -- |r| must clear 0.49 at
    seven observations but only 0.21 at a hundred.

    Worth stating plainly: MDL alone would *not* have caught the first live
    run's false positive (it scores +2.3 bits). The alignment, the precision
    weighting and the clock are what reject it; MDL's contribution is removing
    the arbitrary threshold, not doing the rejecting.
    """
    if r is None or n <= 1:
        return 0.0
    # A perfect fit saves unboundedly many bits in the limit; clamp rather than
    # zero it, since returning 0.0 here would read "worthless" for the one case
    # that is worth the most.
    rho = min(abs(r), 1.0 - 1e-12)
    return -(n / 2) * log2(1 - rho * rho) - (k / 2) * log2(n)


def permutation_p(x: Sequence[float], y: Sequence[float], observed: float,
                  trials: int = PERMUTATIONS,
                  seed: int = PERMUTATION_SEED) -> float:
    """Two-sided p for |r| under random re-pairing, by permutation.

    The bucket counts here are single digits, where the asymptotic t-test on r
    is not trustworthy; permuting the pairing measures the null directly. The
    add-one form keeps p strictly positive, and the seed keeps a committed
    digest reproducible.
    """
    rng = random.Random(seed)
    shuffled = list(y)
    target = abs(observed) - 1e-12
    hits = 0
    for _ in range(trials):
        rng.shuffle(shuffled)
        if abs(pearson(x, shuffled)) >= target:
            hits += 1
    return (hits + 1) / (trials + 1)


DERIVED = "DERIVED"
UNDERIVABLE = "UNDERIVABLE"
UNBOUNDED_BY_THIS_TERM = "UNBOUNDED_BY_THIS_TERM"
# A topic needs this many claims carrying a residual before an elasticity can be
# fitted to them at all.
MIN_CLAIMS_FOR_COUPLING = 4
# Findings are counted within this many characteristic intervals of a claim, so
# "volume" is measured on the topic's own clock rather than in calendar years.
VOLUME_WINDOW_TAUS = 3.0


@dataclass
class TopicClock:
    """A topic's own timescale, in the form JinnZ2/Simulators `claim-record` uses.

        shelf_life = time_constant / |coupling|

    `tau` is the characteristic interval between arrivals on the topic and
    `coupling` is a *dimensionless* elasticity, d(log residual)/d(log volume) --
    dimensionless because a raw partial derivative carries units and a time
    divided by one of those is not a time.

    The reason this is here rather than in the scan is that the two of them
    answer different questions. The scan says whether a candidate explains the
    residuals; the clock says whether the topic can be resolved at all. Without
    it a topic nobody could look at and a topic that was looked at and came back
    empty are both reported as silence, which is the one failure the retraction
    discipline exists to prevent.
    """

    topic: str
    state: str
    tau_years: Optional[float] = None
    coupling: Optional[float] = None
    shelf_life_years: Optional[float] = None
    reason: str = ""

    @property
    def resolvable(self) -> bool:
        return self.state == DERIVED

    def to_dict(self) -> dict:
        return {
            "type": "topic_clock",
            "topic": self.topic,
            "state": self.state,
            "tau_years": None if self.tau_years is None else round(self.tau_years, 4),
            "coupling": None if self.coupling is None else round(self.coupling, 4),
            "shelf_life_years": (None if self.shelf_life_years is None
                                 else round(self.shelf_life_years, 3)),
            "reason": self.reason,
            "logged_at": datetime.now().isoformat(timespec="seconds"),
        }


def topic_clock(topic: str, dated_claims: Sequence[Tuple[date, Any]],
                topic_dates: Sequence[date]) -> TopicClock:
    """Derive one topic's clock, or say which term stopped the derivation."""
    ordered = sorted(topic_dates)
    gaps = [(b - a).days / 365.25 for a, b in zip(ordered, ordered[1:])
            if (b - a).days > 0]
    if not gaps:
        return TopicClock(topic, UNDERIVABLE,
                          reason="no two findings sit at different dates")
    tau = median(gaps)

    if len(dated_claims) < MIN_CLAIMS_FOR_COUPLING:
        return TopicClock(topic, UNDERIVABLE, tau_years=tau,
                          reason=(f"{len(dated_claims)} claims cannot support an "
                                  f"elasticity; need {MIN_CLAIMS_FOR_COUPLING}"))
    if not any(c.passed or c.failed for _, c in dated_claims):
        # Distinct from a measured zero: nothing was ever tested here, so there
        # is no sensitivity to measure rather than a sensitivity of zero.
        return TopicClock(topic, UNDERIVABLE, tau_years=tau,
                          reason=("no claim on this topic carries a test "
                                  "outcome, so there is no sensitivity to fit"))

    # Volume is measured in the topic's *own* time unit, not in calendar years.
    # A year is arbitrary here and degenerate whenever a topic's whole span is
    # shorter than one -- every claim then sees the same count and no elasticity
    # exists. Counting findings within a window of the topic's characteristic
    # interval makes the measure scale-free, which is the point of giving each
    # topic a clock in the first place.
    window_days = max(1.0, tau * 365.25 * VOLUME_WINDOW_TAUS)
    xs, ys = [], []
    for when, claim in dated_claims:
        count = sum(1 for d in topic_dates
                    if abs((d - when).days) <= window_days)
        if count > 0:
            # The claim's standing itself, not the magnitude of its residual.
            # Beta confidence is strictly inside (0, 1) so its log is defined,
            # and it moves in the direction the evidence moves -- where
            # |residual| discards exactly that and reads a topic whose claims
            # split cleanly for and against as perfectly insensitive.
            xs.append(log2(count))
            ys.append(log2(claim.beta_confidence))
    if len(xs) < MIN_CLAIMS_FOR_COUPLING:
        return TopicClock(topic, UNDERIVABLE, tau_years=tau,
                          reason="too few claims fall near any finding")

    mean_x = sum(xs) / len(xs)
    mean_y = sum(ys) / len(ys)
    denominator = sum((x - mean_x) ** 2 for x in xs)
    if denominator < 1e-12:
        return TopicClock(topic, UNDERIVABLE, tau_years=tau,
                          reason="findings volume does not vary across the claims")
    coupling = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys)) / denominator

    if abs(coupling) < 1e-3:
        # Zero elasticity does not mean "stable forever": it means this term
        # tells you nothing about the shelf life, so the bound has to come from
        # somewhere else. Naming which term failed is the point.
        return TopicClock(topic, UNBOUNDED_BY_THIS_TERM, tau_years=tau,
                          coupling=coupling,
                          reason=("residuals are insensitive to findings volume, "
                                  "so this term bounds nothing"))
    return TopicClock(topic, DERIVED, tau_years=tau, coupling=coupling,
                      shelf_life_years=tau / abs(coupling),
                      reason="")


def topic_clocks(tree: DependencyTree, findings: Sequence) -> List[TopicClock]:
    """One clock per topic, so silence from the scan can be read correctly."""
    rows = [f if isinstance(f, dict) else f.to_dict() for f in findings]
    when_by_url = {}
    for row in rows:
        parsed = parse_date(row.get("date", ""))
        if parsed is not None and row.get("url"):
            when_by_url[row["url"]] = parsed

    clocks = []
    for topic, claims in sorted(tree.by_topic().items()):
        dated = [(when_by_url[c.source_url], c) for c in claims
                 if c.source_url in when_by_url]
        topic_rows = [r for r in rows if r.get("topic") in (topic, None)] or rows
        dates = [d for d in (parse_date(r.get("date", "")) for r in topic_rows)
                 if d is not None]
        if not dates:
            clocks.append(TopicClock(topic, UNDERIVABLE,
                                     reason="no dated findings on this topic"))
            continue
        clocks.append(topic_clock(topic, dated, dates))
    return clocks


def stage_hidden(tree: DependencyTree, findings: Sequence, hidden_path,
                 residual_threshold: float = RESIDUAL_THRESHOLD,
                 correlation_threshold: float = CORRELATION_THRESHOLD,
                 significance: float = SIGNIFICANCE,
                 min_effective: float = MIN_EFFECTIVE_SAMPLE,
                 permutations: int = PERMUTATIONS) -> List[dict]:
    """Scan claim residuals for unmodelled drivers, mirroring modules/hnd.py.

    The residual of a claim is how far its calibrated posterior sits from
    "no idea": `beta_confidence - 0.5`. Signed, because the direction is the
    evidence -- a topic whose claims drift confident as the literature thickens
    is telling you something a topic with random scatter is not.

    Each claim is placed in real time by the finding it was staked from, and
    residuals are combined per bucket, so a correlation is between two things
    measured over the same interval.

    Every gate here is a quantity rather than a convention. A claim is weighted
    by the precision of its own posterior, so evidence-free claims fall out of
    the average on their own (`beta_precision`); a topic must carry standing
    test outcomes at all, because a residual built from an untouched prior is
    not a measurement; the candidate is judged on what it explains *after the
    clock* has explained what it can, since the literature thickening drives
    both sides; and it is kept only if it pays for itself in bits
    (`description_length_gain`) charged against Kish's effective sample size
    rather than the raw bucket count.

    Replayed against the first live run, every topic is now refused and each
    gate earns its keep on a different one. The topic that produced the
    reported `source_diversity` driver kept its evidence (51 standing tests)
    but its seven claims fall into *two* occupied buckets, so there were never
    seven observations to correlate. The two topics reformulation had reset are
    stopped earlier, by the standing-evidence floor. Nothing survives to reach
    the clock test on this corpus, which is the honest outcome for 136 papers.
    """
    rows = [f if isinstance(f, dict) else f.to_dict() for f in findings]
    when_by_url = {}
    for row in rows:
        parsed = parse_date(row.get("date", ""))
        if parsed is not None and row.get("url"):
            when_by_url[row["url"]] = parsed
    suggestions: List[dict] = []

    for topic, claims in sorted(tree.by_topic().items()):
        dated_claims = [(when_by_url[c.source_url], c) for c in claims
                        if c.source_url in when_by_url]
        if len(dated_claims) < MIN_BUCKETS:
            continue
        # Absolute information floor. Weighting sorts out which claims matter
        # relative to each other; it cannot rescue a topic where every claim is
        # an untested prior, because then the weights are merely equal.
        standing = sum(c.passed + c.failed for _, c in dated_claims)
        if standing < MIN_STANDING_TESTS:
            continue

        topic_rows = [r for r in rows if r.get("topic") in (topic, None)] or rows
        topic_dates = [d for d in (parse_date(r.get("date", "")) for r in topic_rows)
                       if d is not None]
        grid = TimeGrid.over(topic_dates, len(dated_claims))
        if grid is None:
            continue

        # Residuals onto the same grid, then keep only the buckets that carry a
        # claim -- and drop those buckets from every candidate too, so both
        # sides stay aligned on the interval rather than on list position.
        binned = grid.bucket(
            (d, (c.beta_confidence - 0.5, beta_precision(c.passed, c.failed)))
            for d, c in dated_claims)
        occupied = [i for i, b in enumerate(binned) if b]
        if len(occupied) < MIN_BUCKETS:
            continue
        # Information adds, so a bucket's weight is the total precision in it
        # and its residual is the precision-weighted mean of its claims.
        residuals, weights = [], []
        for i in occupied:
            total = sum(w for _, w in binned[i])
            residuals.append(sum(v * w for v, w in binned[i]) / total)
            weights.append(total)
        clock = [float(i) for i in occupied]

        mean_abs = sum(abs(r) for r in residuals) / len(residuals)
        if mean_abs < residual_threshold:
            continue
        spread = max(residuals) - min(residuals)
        if spread < RESIDUAL_SPREAD_FLOOR:
            continue
        n_eff = effective_sample_size(weights)
        if n_eff < min_effective:
            continue

        candidates = candidate_series(topic_rows, grid)
        # MDL charges for the search as well as the fit: naming which of the
        # candidates won costs log2(m) bits. Dropping this when the permutation
        # test's Bonferroni correction was replaced left the scan taking the
        # best of several shots for free.
        search_cost = log2(len(candidates)) if len(candidates) > 1 else 0.0
        for name, full_series in candidates:
            series = [full_series[i] for i in occupied]
            r = weighted_pearson(series, residuals, weights)
            if abs(r) <= correlation_threshold:
                continue
            partial = weighted_partial(series, residuals, clock, weights)
            if partial is None:
                continue          # indistinguishable from the clock
            # k=2, not 1: the clock is a fitted term in this model too, and
            # charging for only the candidate understates what was spent.
            gain = description_length_gain(partial, n_eff, k=2) - search_cost
            if gain <= 0:
                continue
            p = (permutation_p(series, residuals, partial, trials=permutations)
                 if permutations > 0 else None)
            suggestions.append({
                "type": "hidden_variable_suggestion",
                "topic": topic,
                "candidate": name,
                "correlation": round(r, 4),
                "partial_correlation": round(partial, 4),
                "description_length_gain_bits": round(gain, 3),
                "p_value": round(p, 5) if p is not None else None,
                "effective_sample_size": round(n_eff, 2),
                "standing_tests": standing,
                "mean_abs_residual": round(mean_abs, 4),
                "residual_spread": round(spread, 4),
                "n_buckets": len(occupied),
                "n_claims": len(dated_claims),
                "evidence": (f"claim residuals on '{topic}' track {name} "
                             f"(r={r:.2f}, {partial:+.2f} once the clock is "
                             f"accounted for) and it pays for itself by "
                             f"{gain:.1f} bits over {n_eff:.1f} effective "
                             f"observations from {standing} standing tests"),
                "logged_at": datetime.now().isoformat(timespec="seconds"),
            })

    if suggestions and hidden_path is not None:
        append_jsonl(hidden_path, suggestions)
    return suggestions


# ---------------------------------------------------------------------------
# stage 6 — calibration
#
# The scan's gates are only worth what its measured error rates say they are.
# This mirrors `SequentialDamageDetector.calibrate_from` in grounding/core/
# damage.py: build streams whose truth is known, run the real detector over
# them, and set the threshold from what comes back rather than from what the
# derivation promised.
# ---------------------------------------------------------------------------

CALIBRATION_SEED = 20260818


def synthetic_topic(rng: random.Random, n_claims: int = 8, *,
                    driver: bool = False, topic: str = "t",
                    spikes: Sequence[int] = (3, 7, 11)) -> Tuple[Any, List[dict]]:
    """A corpus whose truth is known, for measuring the scan against.

    With `driver=False` the evidence on each claim is independent of everything
    else, so any suggestion the scan returns is a false positive by
    construction. With `driver=True` publication volume spikes in `spikes` and
    the well-corroborated claims sit on those spikes -- an association that is
    genuinely there and, because it is not monotone in time, one that survives
    the clock control rather than being manufactured by it.
    """
    tree = DependencyTree()
    findings: List[dict] = []
    for i in range(n_claims):
        month = rng.randint(1, 12)
        if not driver:
            passed, failed = rng.randint(0, 10), rng.randint(0, 10)
        elif month in spikes:
            passed, failed = rng.randint(7, 10), rng.randint(0, 2)
        else:
            passed, failed = rng.randint(0, 2), rng.randint(7, 10)
        url = f"https://example.invalid/{topic}/{i}"
        tree.add_claim(Claim(text=f"synthetic claim {i}", falsification="x",
                             passed=passed, failed=failed,
                             scope={"topic": topic}, source_url=url))
        findings.append({"date": f"2024-{month:02d}-{rng.randint(1, 28):02d}",
                         "topic": topic, "url": url,
                         "source": rng.choice(["arxiv", "crossref"])})
    padded = spikes if driver else range(1, 13)
    for month in padded:
        for k in range(8 if driver else 2):
            findings.append({"date": f"2024-{month:02d}-15", "topic": topic,
                             "url": f"https://example.invalid/pad/{month}/{k}",
                             "source": rng.choice(["arxiv", "crossref"])})
    return tree, findings


def wilson_upper(successes: int, trials: int, z: float = 1.96) -> float:
    """Upper bound of the Wilson score interval for a binomial rate.

    A measured false-positive rate is itself an estimate: 300 trials of a true
    4% rate return anything from 2% to 7% depending on the seed, so calibrating
    against the point estimate promises a rate the next sample can break. The
    bound is what the promise should be made on -- and unlike the normal
    approximation it stays sane when zero events are observed, which is the
    common case at a high floor.
    """
    if trials <= 0:
        return 1.0
    p = successes / trials
    z2 = z * z
    denominator = 1 + z2 / trials
    center = (p + z2 / (2 * trials)) / denominator
    half = z * ((p * (1 - p) / trials + z2 / (4 * trials * trials)) ** 0.5) / denominator
    return min(1.0, center + half)


def scan_operating_characteristic(min_effective: float, *, trials: int = 300,
                                  n_claims: int = 8, seed: int = CALIBRATION_SEED
                                  ) -> Dict[str, float]:
    """Measure (false positive rate, power) of the scan at one n_eff floor.

    Both halves matter and they trade against each other: a floor high enough
    to silence every null corpus also silences most real drivers, and a scan
    that never fires is not thereby correct.
    """
    rates: Dict[str, float] = {}
    for label, driver in (("false_positive_rate", False), ("power", True)):
        rng = random.Random(seed)
        fired = 0
        for _ in range(trials):
            tree, findings = synthetic_topic(
                rng, n_claims=n_claims + (4 if driver else 0), driver=driver)
            if _scan_topics(tree, findings, min_effective):
                fired += 1
        rates[label] = fired / trials
        if not driver:
            rates["false_positive_upper"] = wilson_upper(fired, trials)
    rates["min_effective"] = min_effective
    rates["trials"] = trials
    return rates


def _scan_topics(tree, findings, min_effective: float) -> List[dict]:
    """stage_hidden with no logging and no permutation diagnostic.

    Calibration runs the scan tens of thousands of times, so it skips both the
    write and the 2000-permutation cross-check. Neither is a gate, so what is
    measured here is exactly what production decides on.
    """
    return stage_hidden(tree, findings, None, min_effective=min_effective,
                        permutations=0)


def oracle_operating_characteristic(min_bits: float,
                                    findings: Sequence[dict]) -> Dict[str, Any]:
    """Testimony rates of the stage-4 gate at `min_bits`, on a real corpus.

    The null is cross-topic pairs: two papers retrieved under different topics
    are not about the same subject, so any verdict between them is testimony
    the gate should have refused. It is a *proxy* null and worth naming as one
    -- the collisions that actually corrupted the live drafts were inside a
    single topic (transformer residuals against protein design, both filed
    under residuals) -- but it is the null this corpus can label without a
    human, and a gate that admits unrelated topics certainly admits those.

    Signal is same-topic pairs. Retention is not accuracy: some same-topic
    testimony is a collision too. Read it as the cost side of the trade.
    """
    rows = [r for r in findings if (r.get("abstract") or "").strip()]
    idf = idf_map([r["abstract"] for r in rows])
    null_hits = null_total = sig_hits = sig_total = 0
    for claim_row in rows:
        text = (f"On topic {claim_row['topic']}, {claim_row['title']} reports: "
                f"{first_sentence(claim_row['abstract'])}")
        for other in rows:
            if other["url"] == claim_row["url"]:
                continue
            spoke = corroboration(text, other["abstract"], idf=idf,
                                  topic=claim_row["topic"],
                                  min_bits=min_bits) != 0
            if other["topic"] == claim_row["topic"]:
                sig_total += 1
                sig_hits += spoke
            else:
                null_total += 1
                null_hits += spoke
    return {
        "min_bits": min_bits,
        "false_testimony": null_hits / null_total if null_total else 0.0,
        "false_testimony_upper": wilson_upper(null_hits, null_total),
        "retention": sig_hits / sig_total if sig_total else 0.0,
        "null_pairs": null_total,
        "signal_pairs": sig_total,
    }


def calibrate_corroboration(findings: Sequence[dict],
                            target_false_testimony: float = 0.05,
                            grids: Sequence[float] = (0.0, 4.0, 8.0, 10.0,
                                                      12.0, 14.0, 16.0, 20.0,
                                                      24.0, 32.0),
                            ) -> Dict[str, Any]:
    """Loosest `min_bits` whose measured cross-topic testimony meets target.

    Same contract as `calibrate_scan`: judge on the Wilson upper bound so the
    gate holds on the next corpus rather than only this one, return the whole
    curve because a threshold without its retention cost in view is how a
    filter ends up sound and deaf, and raise rather than silently tighten when
    no value on the grid can make the promise.
    """
    curve = [oracle_operating_characteristic(bits, findings) for bits in grids]
    passing = [row for row in curve
               if row["false_testimony_upper"] <= target_false_testimony]
    if not passing:
        best = min(curve, key=lambda row: row["false_testimony_upper"])
        raise ValueError(
            f"no min_bits in {list(grids)} holds a {target_false_testimony:.0%} "
            f"cross-topic testimony rate; best bound is "
            f"{best['false_testimony_upper']:.1%} at {best['min_bits']} bits")
    chosen = min(passing, key=lambda row: row["min_bits"])
    return {
        "min_bits": chosen["min_bits"],
        "false_testimony": chosen["false_testimony"],
        "false_testimony_upper": chosen["false_testimony_upper"],
        "retention": chosen["retention"],
        "target_false_testimony": target_false_testimony,
        "shipped_default": MIN_SUBJECT_BITS,
        "curve": curve,
    }


def calibrate_scan(target_false_positive: float = 0.05,
                   floors: Sequence[float] = (0.0, 3.0, 4.0, 5.0, 5.5, 6.0,
                                              6.5, 7.0, 8.0),
                   trials: int = 800, n_claims: int = 8,
                   seed: int = CALIBRATION_SEED) -> Dict[str, Any]:
    """Smallest n_eff floor whose *measured* false-positive rate meets target.

    Smallest, not safest: every increment of the floor costs power, so the
    honest choice is the loosest gate that still holds the promise. The whole
    curve is returned with it, because a floor picked without its power cost in
    view is how a detector ends up sound and useless at the same time.

    Raises when no floor in the grid reaches the target -- that means the scan
    cannot make the promise on corpora this size, which is a fact to report
    rather than a threshold to keep raising.
    """
    # Enough trials to resolve the rate being promised: fewer than ~10 expected
    # events and the estimate is noise. damage.py refuses short samples for the
    # same reason.
    needed = int(10 / target_false_positive) if target_false_positive > 0 else 0
    if target_false_positive > 0 and trials < needed:
        raise ValueError(
            f"{trials} trials cannot resolve a {target_false_positive:.0%} rate; "
            f"need ~{needed} so the measurement sees ten false alarms")

    curve = [scan_operating_characteristic(floor, trials=trials,
                                           n_claims=n_claims, seed=seed)
             for floor in floors]
    # Judge on the confidence bound, not the point estimate: the floor has to
    # hold the promise on the next sample too, not merely on this one.
    passing = [row for row in curve
               if row["false_positive_upper"] <= target_false_positive]
    if not passing:
        best = min(curve, key=lambda row: row["false_positive_upper"])
        raise ValueError(
            f"no floor in {list(floors)} holds a {target_false_positive:.0%} "
            f"false-positive rate on {n_claims}-claim corpora; the best bound is "
            f"{best['false_positive_upper']:.1%} at n_eff >= {best['min_effective']}")
    chosen = min(passing, key=lambda row: row["min_effective"])
    return {
        "min_effective": chosen["min_effective"],
        "false_positive_rate": chosen["false_positive_rate"],
        "false_positive_upper": chosen["false_positive_upper"],
        "power": chosen["power"],
        "trials": trials,
        "target_false_positive": target_false_positive,
        "shipped_default": MIN_EFFECTIVE_SAMPLE,
        "curve": curve,
    }


def _report_calibration(trials: int) -> int:
    """Print stage 6's measured operating characteristic. Behind --calibrate."""
    print(f"stage 6 operating characteristic ({trials} trials per point)\n")
    print(f"{'n_eff floor':>12} {'false pos':>10} {'95% upper':>10} {'power':>8}")
    try:
        result = calibrate_scan(trials=trials)
    except ValueError as exc:
        print(f"  calibration failed: {exc}")
        return 1
    for row in result["curve"]:
        mark = "  <- calibrated" if row["min_effective"] == result["min_effective"] else ""
        print(f"{row['min_effective']:12.1f} {row['false_positive_rate']:9.2%} "
              f"{row['false_positive_upper']:9.2%} {row['power']:7.1%}{mark}")
    print()
    print(f"  loosest floor holding a {result['target_false_positive']:.0%} rate: "
          f"n_eff >= {result['min_effective']}")
    print(f"  power there: {result['power']:.1%} -- roughly "
          f"{1 - result['power']:.0%} of real drivers are missed")
    if result["min_effective"] != result["shipped_default"]:
        print(f"  NOTE: the module ships {result['shipped_default']}; "
              f"this measurement says {result['min_effective']}")
    return 0


def _report_oracle_calibration(log_path) -> int:
    """Print stage 4's measured gate. Behind --calibrate-oracle.

    Needs a real corpus: the null is cross-topic pairs, so a synthetic one
    would only measure the generator. Reads the findings log the engine has
    already accumulated.
    """
    rows = read_jsonl(log_path)
    rows = [r for r in rows if (r.get("abstract") or "").strip()]
    if len(rows) < 20:
        print(f"  only {len(rows)} findings with abstracts in {log_path}; "
              f"the cross-topic null needs a corpus to measure against")
        return 1
    print(f"stage 4 corroboration gate, measured on {len(rows)} real abstracts\n")
    print(f"{'min_bits':>9} {'cross-topic':>12} {'95% upper':>10} {'same-topic':>11}")
    try:
        result = calibrate_corroboration(rows)
    except ValueError as exc:
        print(f"  calibration failed: {exc}")
        return 1
    for row in result["curve"]:
        mark = "  <- calibrated" if row["min_bits"] == result["min_bits"] else ""
        print(f"{row['min_bits']:9.1f} {row['false_testimony']:11.2%} "
              f"{row['false_testimony_upper']:10.2%} {row['retention']:10.1%}{mark}")
    print()
    print(f"  loosest gate holding a {result['target_false_testimony']:.0%} "
          f"cross-topic testimony rate: {result['min_bits']} bits")
    print(f"  same-topic testimony retained there: {result['retention']:.1%}")
    print("  the null is cross-topic pairs, a proxy: the collisions that")
    print("  corrupted the live drafts were inside a single topic.")
    if result["min_bits"] != result["shipped_default"]:
        print(f"  NOTE: the module ships {result['shipped_default']}; "
              f"this measurement says {result['min_bits']}")
    return 0


def retract(hidden_path, topic: str, candidate: str, reason: str,
            superseded_by: str = "") -> dict:
    """Withdraw a logged suggestion by *appending*, never by deleting.

    Landauer again, from the direction dormancy.py already argues it: erasure
    is the irreversible operation, computation is not. Deleting the record
    destroys the fact that the engine ever made the error, which is precisely
    the information that makes the correction auditable -- and it is the one
    bit a reader most needs, because a log that silently loses its mistakes
    cannot be distinguished from one that never made any. A retraction keeps
    both states recoverable, so nothing is erased and nothing is hidden. It is
    the same discipline as the reformulation counter: the escape hatch is
    counted rather than closed.
    """
    row = {
        "type": "retraction",
        "topic": topic,
        "candidate": candidate,
        "reason": reason,
        "superseded_by": superseded_by,
        "logged_at": datetime.now().isoformat(timespec="seconds"),
    }
    append_jsonl(hidden_path, [row])
    return row


def standing_suggestions(rows: Sequence[dict]) -> List[dict]:
    """The suggestions in a hidden-variable log that have not been retracted."""
    withdrawn = {(r.get("topic"), r.get("candidate")) for r in rows
                 if r.get("type") == "retraction"}
    return [r for r in rows
            if r.get("type") == "hidden_variable_suggestion"
            and (r.get("topic"), r.get("candidate")) not in withdrawn]


# ---------------------------------------------------------------------------
# stage 7 — consolidate
# ---------------------------------------------------------------------------

def stage_consolidate(tree: DependencyTree, topics: List[dict], unknown_path,
                      hidden_path, hypotheses_dir) -> Dict[str, Any]:
    """Write one hypothesis draft per topic, regenerated from the live tree."""
    hypotheses_dir = Path(hypotheses_dir)
    hypotheses_dir.mkdir(parents=True, exist_ok=True)

    unknowns = read_jsonl(unknown_path)
    # Retracted suggestions stay in the log but must not reach a draft.
    hidden = standing_suggestions(read_jsonl(hidden_path))
    grouped = tree.by_topic()
    tree.propagate()

    names = [t["name"] for t in topics] or sorted(grouped)
    written, new_hypotheses = [], []

    for name in names:
        claims = grouped.get(name, [])
        surviving = [c for c in claims if c.status == "survived"]
        refuted = [c for c in claims if c.status == "falsified"]
        active = [c for c in claims if c.status == "active"]
        untested = [c for c in claims if c.status == "untested"]
        topic_unknowns = [u for u in unknowns if u.get("topic") == name]
        topic_hidden = [h for h in hidden if h.get("topic") == name]
        if not (claims or topic_unknowns or topic_hidden):
            continue  # a configured topic that found nothing gets no draft

        node = tree.tree.nodes.get(name)
        confidence = node.confidence if node else 0.5
        if len(surviving) >= NEW_HYPOTHESIS_MIN_CLAIMS:
            new_hypotheses.append(name)

        path = hypotheses_dir / f"{slugify(name)}.md"
        path.write_text(_hypothesis_markdown(
            name, confidence, surviving, refuted, active, untested,
            topic_hidden, topic_unknowns), encoding="utf-8")
        written.append(path)

    return {
        "hypothesis_files": len(written),
        "paths": [str(p) for p in written],
        "new_hypotheses": new_hypotheses,
    }


def _claim_lines(claims: List[Claim]) -> List[str]:
    if not claims:
        return ["_none_"]
    lines = []
    for claim in sorted(claims, key=lambda c: (-c.beta_confidence, c.text)):
        title, body = split_claim_text(claim.text)
        lines.append(f"- **{title}** — {body}" if title else f"- **{body}**")
        lines.append(f"  - falsification: {claim.falsification}")
        lines.append(f"  - word-count votes (a hint): {claim.passed} for / "
                     f"{claim.failed} against, "
                     f"beta-confidence {claim.beta_confidence:.2f}")
        if claim.measured:
            lines.append(f"  - measured: {claim.measured_passed} held / "
                         f"{claim.measured_failed} failed")
        if claim.source_url:
            lines.append(f"  - source: {claim.source_url}")
        if claim.reformulation_count:
            lines.append(f"  - reformulated {claim.reformulation_count}x")
        for flag in claim.meta_flags:
            lines.append(f"  - flag: {flag}")
    return lines


def _hypothesis_markdown(topic: str, confidence: float, surviving: List[Claim],
                         refuted: List[Claim], active: List[Claim],
                         untested: List[Claim],
                         hidden: List[dict], unknowns: List[dict]) -> str:
    stamp = date.today().isoformat()
    lines = [
        f"# Hypothesis draft — {topic}",
        "",
        f"_Regenerated {stamp} by `scripts/hypothesis_engine.py`. "
        f"Node confidence {confidence:.2f}; "
        f"{len(surviving)} surviving / {len(active)} active / "
        f"{len(refuted)} refuted / {len(untested)} untested claims._",
        "",
        "Cross-source corroboration is weak evidence — corroboration is not "
        "replication. Treat this as a starting point for human review, not a "
        "finding. Open questions with methods and falsifiers are in "
        "[RESEARCH_GAPS.md](RESEARCH_GAPS.md).",
        "",
        "## Supporting claims",
        "",
    ]
    lines += _claim_lines(surviving + active)
    lines += ["", "## Contradicted/refuted claims", ""]
    lines += _claim_lines(refuted)
    lines += ["", "## Untested claims", "",
              "Nothing here has been measured. The votes count supporting and "
              "contradicting words in other abstracts; they order this list "
              "and never change a claim's status.", ""]
    lines += _claim_lines(untested)
    lines += ["", "## Hidden-variable suspects", ""]
    if hidden:
        for row in hidden:
            lines.append(f"- {row.get('evidence', row.get('candidate', 'unknown'))}")
    else:
        lines.append("_none_")
    lines += ["", "## Open unknowns", ""]
    if unknowns:
        for row in unknowns:
            lines.append(f"- [{row.get('flag', 'unknown')}] {row.get('text', '')}")
            if row.get("reason"):
                lines.append(f"  - {row['reason']}")
    else:
        lines.append("_none_")
    lines.append("")
    return "\n".join(lines)


def write_report(path, stats: Dict[str, Any]) -> str:
    """Render the run report; the NEW HYPOTHESIS marker is the workflow's cue."""
    lines = [
        f"# Hypothesis engine report — {date.today().isoformat()}",
        "",
        f"- findings seen: {stats['found']} ({stats['new']} new, "
        f"{stats['skipped']} already logged)",
        f"- claims staked: {stats['claims']} ({stats['unknown']} routed to the "
        f"unknown journal: {stats.get('off_scope', 0)} off-scope, "
        f"{stats.get('unfalsifiable', stats['unknown'])} unfalsifiable)",
        f"- word-count votes: {stats['test']['passed']} for / "
        f"{stats['test']['failed']} against / "
        f"{stats['test']['skipped']} no signal",
        f"- reformulations: {stats['modify']['reformulated']} "
        f"({stats['modify']['escape_hatched']} escape-hatched out of the tree)",
        # Votes are the run's activity, not a verdict on any claim. Stating how
        # many claims have been measured beside them keeps a digest from reading
        # as better-supported than it is.
        f"- claims measured: {stats.get('measured', 0)}/"
        f"{stats.get('tree_size', 0)} (the rest read as untested; "
        f"{stats.get('evidenced', 0)} carry at least one word-count vote)",
        f"- hidden-variable suggestions: {len(stats['hidden'])}",
        # Silence from the scan means two different things, and the clock is
        # what separates them: a topic that was searched and came back empty,
        # from one whose timescale could not be derived so it was never
        # searchable in the first place.
        f"- topics whose clock derives (so a null scan means something): "
        f"{sum(1 for c in stats.get('clocks', []) if c.resolvable)}"
        f"/{len(stats.get('clocks', []))}",
        f"- hypothesis drafts written: {stats['consolidate']['hypothesis_files']}",
    ]
    render = stats.get("render")
    if render:
        lines.append(f"- research gaps open: {render['open_gaps']} "
                     f"({len(render['new_ids'])} new ids, {render['retired']} "
                     f"retired) → `hypotheses/RESEARCH_GAPS.md`")
        if render["new_ids"]:
            lines.append(f"- new gap ids: {', '.join(render['new_ids'])}")
    lines.append("")
    for row in stats["hidden"]:
        lines.append(f"- hidden variable: {row['evidence']}")
    if stats["hidden"]:
        lines.append("")
    unresolved = [c for c in stats.get("clocks", []) if not c.resolvable]
    if unresolved:
        lines.append("Topics not searchable this run (no driver can be ruled "
                     "in *or* out on them):")
        for clock in unresolved:
            lines.append(f"- {clock.topic} -- {clock.state}: {clock.reason}")
        lines.append("")

    new = stats["consolidate"]["new_hypotheses"]
    if new:
        lines.append(f"## {NEW_HYPOTHESIS_MARKER}")
        lines.append("")
        lines.append(f"{NEW_HYPOTHESIS_MIN_CLAIMS}+ surviving claims on:")
        for name in new:
            lines.append(f"- {name} → `hypotheses/{slugify(name)}.md`")
        lines.append("")

    report = "\n".join(lines)
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(report, encoding="utf-8")
    return report


# ---------------------------------------------------------------------------
# stage 8: render gaps for experimenters (RESEARCH_RENDER.md §3)
# ---------------------------------------------------------------------------
#
# The per-topic drafts face the claim tree. A person with a lab needs the
# other direction: what is open, how to go get it, and what settles it. This
# stage renders the tree's real gap material -- claims the corpus splits on,
# claims it mostly contradicts, claims that could not hold a fixed falsifier,
# standing hidden-variable suggestions -- into RESEARCH_RENDER's gap fields,
# under ids that never renumber. Untested claims are markers, not gaps: no
# source in the sample touched them, which is a fact about the sample.

GAP_SPLIT_BAND = (0.3, 0.7)
GAP_MIN_TESTS = 2
_KIND_ORDER = {"contested": 0, "contradicted": 1, "escape": 2, "hidden": 3}
_CLAIM_TEXT = re.compile(
    r"^On topic (?P<topic>.+?), (?P<title>.+?) reports: (?P<body>.*)$", re.S)
_PREFIX_STOP = {"and", "of", "the", "a", "an", "for", "from", "in", "on",
                "to", "with", "by", "llm"}


_SCOPE_NOTE = re.compile(r"\s*\(scope narrowed:[^)]*\)")


def split_claim_text(text: str) -> Tuple[str, str]:
    """('title', 'reported sentence') from the engine's claim phrasing.

    Reformulation appends "(scope narrowed: ...)" notes; they stay in the tree
    and are dropped here, because the reformulation count is reported on its
    own and the notes say nothing a reader can act on.
    """
    m = _CLAIM_TEXT.match(text or "")
    if not m:
        return "", _SCOPE_NOTE.sub("", text or "").strip()
    return m.group("title").strip(), _SCOPE_NOTE.sub("", m.group("body")).strip()


def topic_prefix(name: str, taken: Iterable[str] = ()) -> str:
    """Three-letter id prefix from a topic name, unique against `taken`."""
    taken = set(taken)
    words = [w for w in re.findall(r"[A-Za-z]+", name)
             if w.lower() not in _PREFIX_STOP] or ["GAP"]
    candidates = ["".join(w[0] for w in words[:3]).upper().ljust(3, "X")]
    letters = "".join(words).upper()
    candidates += [letters[0] + a + b for a, b in zip(letters[1:], letters[2:])]
    for cand in candidates:
        if cand not in taken:
            return cand
    n = 2
    while f"{candidates[0][:2]}{n}" in taken:
        n += 1
    return f"{candidates[0][:2]}{n}"


def load_gap_registry(path) -> dict:
    path = Path(path)
    if path.exists():
        reg = json.loads(path.read_text(encoding="utf-8"))
    else:
        reg = {}
    reg.setdefault("prefixes", {})
    reg.setdefault("next", {})
    reg.setdefault("gaps", {})
    return reg


def save_gap_registry(path, reg: dict) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(reg, indent=2, sort_keys=True), encoding="utf-8")


def assign_gap_id(reg: dict, topic: str, key: str, today: str) -> Tuple[str, bool]:
    """Permanent id for `key`; returns (id, is_new). Never renumbers."""
    if key in reg["gaps"]:
        reg["gaps"][key]["last_seen"] = today
        return reg["gaps"][key]["id"], False
    prefix = reg["prefixes"].get(topic)
    if prefix is None:
        prefix = topic_prefix(topic, reg["prefixes"].values())
        reg["prefixes"][topic] = prefix
    n = reg["next"].get(prefix, 1)
    reg["next"][prefix] = n + 1
    gap_id = f"{prefix}_{n:03d}"
    reg["gaps"][key] = {"id": gap_id, "topic": topic, "first_seen": today,
                        "last_seen": today}
    return gap_id, True


def classify_gap(claim) -> Optional[str]:
    """'contested' / 'contradicted' / None. Needs real testimony both ways."""
    tests = claim.passed + claim.failed
    if tests < GAP_MIN_TESTS:
        return None
    lo, hi = GAP_SPLIT_BAND
    if claim.passed and claim.failed and lo <= claim.beta_confidence <= hi:
        return "contested"
    if claim.failed > claim.passed:
        return "contradicted"
    return None


def gap_entries(tree: DependencyTree, unknowns: Sequence[dict],
                hidden: Sequence[dict]) -> List[dict]:
    """Every gap the current tree and logs support, unnumbered."""
    entries: List[dict] = []
    for claim in tree.claims.values():
        kind = classify_gap(claim)
        if kind is None:
            continue
        title, body = split_claim_text(claim.text)
        entries.append({
            "key": f"{kind}:{claim.id}", "kind": kind, "topic": claim.topic,
            "title": title, "body": body, "url": claim.source_url or "",
            "passed": claim.passed, "failed": claim.failed,
            "beta": claim.beta_confidence,
            "tested_against": list(claim.tested_against),
            "reformulated": claim.reformulation_count,
        })
    seen_escape = set()
    for row in unknowns:
        if row.get("flag") != "escape-hatch":
            continue
        # The journal is append-only, so a claim re-staked and escape-hatched
        # again appears twice, and one paper arrives from several sources under
        # different urls; the paper is the identity, not the log line.
        title, body = split_claim_text(row.get("text", ""))
        ident = (" ".join(title.lower().split()) or row.get("url")
                 or row.get("text", ""))
        if ident in seen_escape:
            continue
        seen_escape.add(ident)
        entries.append({
            "key": "escape:" + _digest(ident)[:16],
            "kind": "escape", "topic": row.get("topic", "unscoped"),
            "title": title, "body": body, "url": row.get("url", ""),
            "passed": 0, "failed": 0, "beta": 0.5, "tested_against": [],
            "reason": row.get("reason", ""),
        })
    for row in hidden:
        cand = row.get("candidate", "unknown")
        entries.append({
            "key": f"hidden:{row.get('topic', 'unscoped')}:{cand}",
            "kind": "hidden", "topic": row.get("topic", "unscoped"),
            "title": cand, "body": row.get("evidence", ""), "url": "",
            "passed": 0, "failed": 0, "beta": 0.5, "tested_against": [],
        })
    # A deterministic order is what makes newly assigned ids reproducible.
    entries.sort(key=lambda e: (e["topic"], _KIND_ORDER[e["kind"]],
                                -(e["passed"] + e["failed"]), e["key"]))
    return entries


# Shared protocols. Every gap of a kind is run the same way, so the steps are
# written once and each entry carries only what is specific to it -- the same
# method pasted thirty times is what made the old drafts unreadable.
GAP_PROTOCOLS = {
    "R": {
        "name": "Replication split",
        "kinds": ("contested", "contradicted"),
        "class": "EMPIRICAL", "state": "UNDER_STUDY",
        "method": [
            "Read the source and every cross-read source in full, not the abstract.",
            "Tabulate per source: data, scale, metric, setting, assumptions.",
            "Find the condition that differs between corroborating and contradicting sources.",
            "Replicate the source once under its own stated conditions.",
            "Replicate again varying only the separating condition.",
        ],
        "own": "rerun the stated method, data or benchmark under the source's own conditions",
        "hands": "the authors of the source and of the cross-read sources",
        "deliverable": "A condition table across sources plus one replication "
                       "under the stated conditions.",
        "falsifier": "The replication under stated conditions fails to "
                     "reproduce the reported result (claim refuted as stated); "
                     "or it reproduces and varying the separating condition "
                     "changes nothing (the split came from the reading, not "
                     "the world).",
        "opens": "A separating condition is a hidden-variable candidate for the "
                 "topic — stake it as a claim. A claim that holds becomes an "
                 "anchor other claims can be tested against.",
    },
    "M": {
        "name": "Operationalise",
        "kinds": ("escape",),
        "class": "METHODOLOGICAL", "state": "UNDEFINED",
        "method": [
            "List every operational term in the claim.",
            "For each, find whether the field has an agreed measurement protocol.",
            "Write the claim's falsifier in measured terms.",
            "Test the rewritten claim once against existing data.",
        ],
        "own": "operational definitions for each term the claim relies on",
        "hands": "the source's authors; practitioners who measure its key terms",
        "deliverable": "An operational definition and a falsifiable restatement "
                       "— or a documented finding that none exists yet.",
        "falsifier": "A measurable falsifier is written and existing data can "
                     "evaluate it (gap closes). If no term can be "
                     "operationalised, the claim stays a marker and that is the "
                     "recorded result.",
        "opens": "A falsifiable restatement re-enters the claim tree and is "
                 "tested like any other claim.",
    },
    "H": {
        "name": "Driver check",
        "kinds": ("hidden",),
        "class": "EMPIRICAL", "state": "UNMEASURED",
        "method": [
            "Place the topic's claims and the candidate on one shared time grid.",
            "Control for elapsed time.",
            "Test on a held-out later window.",
            "Look for a mechanism in the literature.",
        ],
        "own": "the candidate series and the claims on one time grid",
        "hands": "researchers who track the candidate quantity",
        "deliverable": "A held-out test with time controlled, and a mechanism "
                       "search.",
        "falsifier": "The association vanishes on the held-out window or after "
                     "controlling for time.",
        "opens": "A surviving driver becomes a scoped claim; a vanished one is "
                 "retracted — logged, never deleted.",
    },
}
_PROTOCOL_OF = {k: code for code, p in GAP_PROTOCOLS.items() for k in p["kinds"]}


def _protocol_markdown() -> List[str]:
    lines = ["## Protocols", "",
             "Each gap names one. The steps are shared; what differs per gap "
             "is the claim, its sources and its record.", ""]
    for code, p in GAP_PROTOCOLS.items():
        lines += [f'<a id="protocol-{code.lower()}"></a>', "",
                  f"### Protocol {code} — {p['name']} "
                  f"({p['class']}, `{p['state']}`)", "", "**Method:**"]
        lines += [f"{i}. {step}" for i, step in enumerate(p["method"], 1)]
        lines += ["",
                  f"**Your own data:** {p['own']}  ",
                  f"**Someone's hands:** {p['hands']}  ",
                  f"**Expected deliverable:** {p['deliverable']}  ",
                  f"**Falsifier:** {p['falsifier']}  ",
                  f"**What it opens:** {p['opens']}", ""]
    return lines


def _gap_markdown(gap_id: str, e: dict, disciplines: str,
                  sources: Dict[str, Tuple[str, str]]) -> List[str]:
    code = _PROTOCOL_OF[e["kind"]]
    p = GAP_PROTOCOLS[code]
    label = (e["title"] or e["body"] or e["key"])[:110]
    lines = [f"### {gap_id} · {p['class']} · `{p['state']}` — {label}", ""]
    if e["kind"] in ("contested", "contradicted"):
        lean = "splits on" if e["kind"] == "contested" else "mostly contradicts"
        lines.append(f"**Gap:** the sample {lean} this claim — "
                     f"{e['passed']} corroborating / {e['failed']} contradicting "
                     f"readings, beta {e['beta']:.2f}"
                     + (f", reformulated {e['reformulated']}×"
                        if e.get("reformulated") else "") + ".")
        lines.append("")
        lines.append(f"**Question:** does the result in “{e['title'] or 'the source'}” "
                     "hold under its stated conditions, and which condition "
                     "separates the sources that disagree?")
    elif e["kind"] == "escape":
        lines.append("**Gap:** failed, was reformulated, failed again until it "
                     "left the tree — no fixed falsifier held."
                     + (f" {e['reason']}" if e.get("reason") else ""))
        lines.append("")
        lines.append("**Question:** what measurement would make this claim "
                     "falsifiable — what result would count against it?")
    else:
        lines.append(f"**Gap:** {e['body'] or 'standing hidden-variable suggestion'}")
        lines.append("")
        lines.append(f"**Question:** does “{e['title']}” drive this topic's claim "
                     "residuals, or does the association come from elapsed "
                     "time or retrieval?")
    lines.append("")
    if e["body"] and e["kind"] != "hidden":
        lines.append(f"**Claim as extracted:** {e['body']}")
        lines.append("")
    lines.append(f"**Disciplines:** {disciplines}")
    lines.append("")
    lines.append("**Existing record:**")
    if e["url"]:
        lines.append(f"- source: [{e['title'] or e['url']}]({e['url']})")
    for h in e["tested_against"][:6]:
        title, url = sources.get(h, ("", ""))
        if url:
            lines.append(f"- cross-read: [{title or url}]({url})")
    if len(e["tested_against"]) > 6:
        lines.append(f"- … {len(e['tested_against']) - 6} more in "
                     "`data/findings_log.jsonl`")
    lines.append("")
    lines.append(f"**Run:** [Protocol {code} — {p['name']}](#protocol-{code.lower()})")
    lines.append("")
    return lines


def stage_render(tree: DependencyTree, topics: List[dict], unknown_path,
                 hidden_path, hypotheses_dir, registry_path,
                 today: Optional[str] = None,
                 findings_path=None) -> Dict[str, Any]:
    """Write RESEARCH_GAPS.md and the hypotheses/ index from the live tree."""
    today = today or date.today().isoformat()
    hypotheses_dir = Path(hypotheses_dir)
    hypotheses_dir.mkdir(parents=True, exist_ok=True)
    reg = load_gap_registry(registry_path)
    unknowns = read_jsonl(unknown_path)
    hidden = standing_suggestions(read_jsonl(hidden_path))
    entries = gap_entries(tree, unknowns, hidden)

    disciplines = {t["name"]: ", ".join(t.get("disciplines", [])) for t in topics}
    # tested_against holds finding hashes; resolve them to titled links.
    sources = {row.get("hash", ""): (row.get("title", ""), row.get("url", ""))
               for row in read_jsonl(findings_path)} if findings_path else {}
    order = [t["name"] for t in topics]
    seen_keys, new_ids = set(), []
    numbered: Dict[str, List[Tuple[str, dict]]] = {}
    for e in entries:
        gap_id, is_new = assign_gap_id(reg, e["topic"], e["key"], today)
        reg["gaps"][e["key"]]["kind"] = e["kind"]
        reg["gaps"][e["key"]]["label"] = (e["title"] or e["body"])[:110]
        seen_keys.add(e["key"])
        if is_new:
            new_ids.append(gap_id)
        numbered.setdefault(e["topic"], []).append((gap_id, e))
    for key, row in reg["gaps"].items():
        row["standing"] = key in seen_keys

    grouped = tree.by_topic()
    untested = {name: [c for c in claims if c.passed + c.failed == 0]
                for name, claims in grouped.items()}
    names = order + sorted(set(numbered) - set(order))

    lines = [
        "# RESEARCH_GAPS.md",
        "",
        "**This is an automated triage of a literature sample, not a set of "
        "findings.** Each claim is the first sentence of an abstract — often "
        "background rather than the paper's result, so read the source before "
        "running anything. "
        "“Corroborating” and “contradicting” mean another abstract's sentences "
        "on a shared subject lean for or against it — cross-reading, not "
        "replication. Every entry is a starting point someone with a lab, "
        "data, or a desk can pick up.",
        "",
        f"_Regenerated {today} by `scripts/hypothesis_engine.py` (stage 8). "
        "Format: `RESEARCH_RENDER.md` §3. Ids are permanent: a gap that drops "
        "out keeps its id and moves to **Retired ids**; ids are never "
        "renumbered._",
        "",
        "**Classes:** EMPIRICAL — a measurement nobody has made · "
        "METHODOLOGICAL — a procedure nobody has defined.  ",
        "**Knowledge states:** `UNDER_STUDY` sources disagree, value "
        "provisional · `UNDEFINED` no agreed falsifier · `UNMEASURED` no "
        "value.",
        "",
        "**To pick one up:** choose a gap, open its source, run the protocol it "
        "names, and report the result against the gap id (an issue titled "
        "with the id is enough).",
        "",
        "## Contents",
        "",
    ]
    for name in names:
        prefix = reg["prefixes"].get(name, "—")
        n = len(numbered.get(name, []))
        lines.append(f"- [{name}](#{slugify(name)}) · `{prefix}` · {n} open "
                     f"gap{'s' if n != 1 else ''} · "
                     f"{len(untested.get(name, []))} untested markers")
    lines.append("- [Protocols](#protocols) · [Retired ids](#retired-ids)")
    lines.append("")
    lines += _protocol_markdown()

    for name in names:
        prefix = reg["prefixes"].get(name)
        lines += [f'<a id="{slugify(name)}"></a>', "",
                  f"## {name}" + (f" (`{prefix}`)" if prefix else ""), ""]
        disc = disciplines.get(name) or ("not set — add a `disciplines` list "
                                         "to this topic in config/topics.json")
        rows = numbered.get(name, [])
        if not rows:
            lines += ["_No open gaps: no claim here has testimony both ways "
                      "yet._", ""]
        for gap_id, e in rows:
            lines += _gap_markdown(gap_id, e, disc, sources)
        markers = untested.get(name, [])
        if markers:
            lines += ["#### Markers — untested in this sample", "",
                      "No source in the sample spoke to these. That is a fact "
                      "about the sample, not about the claim.", ""]
            for c in sorted(markers, key=lambda c: c.text):
                title, body = split_claim_text(c.text)
                link = f" — [source]({c.source_url})" if c.source_url else ""
                lines.append(f"- {title or body[:110]}{link}")
            lines.append("")

    retired = sorted((row for row in reg["gaps"].values()
                      if not row.get("standing")), key=lambda r: r["id"])
    lines += ['<a id="retired-ids"></a>', "", "## Retired ids", ""]
    if retired:
        lines.append("Ids that no longer qualify as open (claim resolved, "
                     "retired off-scope, or re-staked). Kept so a citation "
                     "never points at a reused id.")
        lines.append("")
        for row in retired:
            lines.append(f"- `{row['id']}` · {row.get('kind', '?')} · "
                         f"last seen {row['last_seen']} · {row.get('label', '')}")
    else:
        lines.append("_none yet_")
    lines.append("")
    (hypotheses_dir / "RESEARCH_GAPS.md").write_text("\n".join(lines),
                                                     encoding="utf-8")

    index = [
        "# hypotheses/",
        "",
        "Generated weekly by `scripts/hypothesis_engine.py`. **Start at "
        "[RESEARCH_GAPS.md](RESEARCH_GAPS.md)** — open questions with a "
        "method, a falsifier, and what each one opens.",
        "",
        "| topic | id prefix | open gaps | untested markers | claim draft |",
        "|---|---|---|---|---|",
    ]
    for name in names:
        draft = hypotheses_dir / f"{slugify(name)}.md"
        link = f"[{draft.name}]({draft.name})" if draft.exists() else "—"
        index.append(f"| {name} | `{reg['prefixes'].get(name, '—')}` | "
                     f"{len(numbered.get(name, []))} | "
                     f"{len(untested.get(name, []))} | {link} |")
    index += ["",
              "Claim drafts face the claim tree (what the sample says); "
              "RESEARCH_GAPS faces forward (what to go measure). Neither is "
              "a finding.", ""]
    (hypotheses_dir / "README.md").write_text("\n".join(index), encoding="utf-8")
    save_gap_registry(registry_path, reg)
    return {"open_gaps": len(entries), "new_ids": new_ids,
            "retired": len(retired)}


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def load_config(path) -> List[dict]:
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    topics = payload.get("topics", [])
    if not topics:
        raise SystemExit(f"no topics in {path}")
    return topics


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--config", default=str(REPO_ROOT / "config" / "topics.json"))
    parser.add_argument("--dry-run", action="store_true",
                        help="skip all network access and use the sample findings")
    parser.add_argument("--max-per-topic", type=int, default=10,
                        help="cap results per query per source")
    parser.add_argument("--data-dir", default=str(REPO_ROOT / "data"))
    parser.add_argument("--hypotheses-dir", default=str(REPO_ROOT / "hypotheses"))
    parser.add_argument("--sample", default=str(REPO_ROOT / "scripts" / "sample_findings.json"))
    parser.add_argument("--calibrate-oracle", action="store_true",
                        help="print stage 4's measured corroboration gate "
                             "and exit")
    parser.add_argument("--calibrate", action="store_true",
                        help="measure stage 6's false-positive rate and power "
                             "on synthetic corpora, then exit")
    parser.add_argument("--calibration-trials", type=int, default=4000)
    args = parser.parse_args(argv)

    if args.calibrate:
        return _report_calibration(args.calibration_trials)
    if args.calibrate_oracle:
        return _report_oracle_calibration(Path(args.data_dir) / "findings_log.jsonl")

    data_dir = Path(args.data_dir)
    data_dir.mkdir(parents=True, exist_ok=True)
    log_path = data_dir / "findings_log.jsonl"
    unknown_path = data_dir / "unknown_journal.jsonl"
    reform_path = data_dir / "reformulations.jsonl"
    hidden_path = data_dir / "hidden_variables.jsonl"
    tree_path = data_dir / "claim_tree.json"

    topics = load_config(args.config)

    print("1. explore")
    findings = stage_explore(topics, max_per_topic=args.max_per_topic,
                             dry_run=args.dry_run, sample_path=args.sample,
                             sleep=0.0 if args.dry_run else DEFAULT_SLEEP)

    print("2. log")
    new, skipped = stage_log(findings, log_path)
    print(f"   {len(new)} new, {skipped} already logged")

    tree = load_tree(tree_path)
    scope_phrases = {t["name"]: topic_phrases(t["name"], t.get("queries", ()))
                     for t in topics}
    # The tree outlives any single run, so a gate added at stake time has to be
    # applied backwards once or the drafts keep opening with what it was built
    # to exclude.
    retired = stage_rescope(tree, scope_phrases, read_jsonl(log_path),
                            unknown_path)
    if retired:
        print(f"   {retired} existing claims retired as off-scope")

    print("3. claim")
    made, unknown_count = stage_claim(new, tree, unknown_path,
                                      scope_phrases=scope_phrases)
    print(f"   {len(made)} staked, {unknown_count} not stakeable "
          f"(off-scope or unfalsifiable)")

    print("4. test")
    test_stats = stage_test(tree, read_jsonl(log_path))
    print(f"   word-count votes: {test_stats['passed']} for, "
          f"{test_stats['failed']} against")

    print("5. modify")
    modify_stats = stage_modify(tree, unknown_path, reform_path)
    print(f"   {modify_stats['reformulated']} reformulated, "
          f"{modify_stats['escape_hatched']} escape-hatched")

    print("6. hidden")
    findings_log = read_jsonl(log_path)
    # Clocks first: they say which topics could be looked at, so that a scan
    # returning nothing can be told apart from a scan that could not run.
    clocks = topic_clocks(tree, findings_log)
    append_jsonl(hidden_path, [c.to_dict() for c in clocks])
    hidden = stage_hidden(tree, findings_log, hidden_path)
    resolvable = sum(1 for c in clocks if c.resolvable)
    print(f"   {len(hidden)} suggestions "
          f"({resolvable}/{len(clocks)} topics resolvable)")
    for clock in clocks:
        if not clock.resolvable:
            print(f"   {clock.state}: {clock.topic} -- {clock.reason}")

    print("7. consolidate")
    consolidated = stage_consolidate(tree, topics, unknown_path, hidden_path,
                                     args.hypotheses_dir)
    save_tree(tree, tree_path)

    print("8. render")
    rendered = stage_render(tree, topics, unknown_path, hidden_path,
                            args.hypotheses_dir, data_dir / "gap_registry.json",
                            findings_path=log_path)
    print(f"   {rendered['open_gaps']} open gaps "
          f"({len(rendered['new_ids'])} new ids, {rendered['retired']} retired)")

    report = write_report(data_dir / "engine_report.md", {
        "found": len(findings), "new": len(new), "skipped": skipped,
        "claims": len(made), "unknown": unknown_count,
        "off_scope": getattr(stage_claim, "last_breakdown", {}).get("off-scope", 0),
        "unfalsifiable": getattr(stage_claim, "last_breakdown", {}).get("unfalsifiable", 0),
        "test": test_stats, "modify": modify_stats, "hidden": hidden,
        "consolidate": consolidated,
        "render": rendered,
        "clocks": clocks,
        "evidenced": sum(1 for c in tree.claims.values() if c.passed or c.failed),
        "measured": sum(1 for c in tree.claims.values() if c.measured),
        "tree_size": len(tree.claims),
    })
    print()
    print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
