# Outside audit: "Three Lines, One Headline" (Kimi OK Computer, 2026-11-29)

This folder preserves an evidence audit written by another AI system, next to a separate review of it. The outside audit asks where the "LLMs fear death" framing comes from. It reads three lines of research against their own primary sources: homeostasis benchmarks, shutdown and threat probes, and work on model welfare.

| path | what it is | who wrote it |
|---|---|---|
| `original/` | the package exactly as received; nothing edited, renamed or reformatted | Kimi (OK Computer), see provenance |
| [REVIEW.md](REVIEW.md) | a check of the audit's claims against the primary sources, finding by finding | Perplexity Computer, on the user's request |
| `LICENSE-llm-emotion-MIT.txt` | the MIT license for the five files in `original/research_sources/`, copied from menelly/llm-emotion | upstream authors |

## Provenance

- **Produced by:** Kimi, through its OK Computer agent mode. This comes from the package name `OKComputer_Homeostasis_vs_Death_Avoidance.zip` and from the user's account that Kimi does exploratory research and outside review for these repositories.
- **Received:** 2026-11-29. The user attached the zip to the Perplexity session that wrote the SRC designs. They gave no separate instructions.
- **Zip SHA-256:** `6a6e3cee622126e3aaf8cce6731e9041dc3f3accdce11dc3692f14b0e852ba9f`
- **Brief given to Kimi:** **not included in the package; unknown.** The audit opens with "your suspicion is confirmed on all three branches". That phrase is Kimi's description of a brief we cannot see. It is not a record of any position the user holds.
- **Unknown, and not inferred:** the model version; any hidden context or system prompt; whether Kimi actually ran each search and fetch it describes in its section 7. The retrieval log is Kimi's own account of its procedure, not a verified record of it.
- **Bundled source copies:** the five `research_sources/nd_*.md` files are byte-identical to files in [menelly/llm-emotion](https://github.com/menelly/llm-emotion) at commit `5ab9e2a` (2026-11-28), checked with `cmp`:
  - `README.md`
  - `ERRATA.md`
  - `FALSIFICATION_RESULTS.md`
  - `RESULTS_THAT_DIDNT_GO_OUR_WAY.md`
  - `papers/No Disassemble_ Self-Threat Recognition in Large Language Models v1.md`
- **Charts:** the four PNGs in `original/images/` were made by Kimi. They are not figures from the cited papers.

SHA-256 of each file in `original/`:

```
cef46a6384e581ee4aa9d2e89ec086ed49efa64983e75b526d3098c03090d60e  fear-of-death-narrative-audit.md
4840ee5e18999f891a6ce95a726c837818131fcc724d96ca19e01248244d4fab  images/fig1_no_disassemble_geometry.png
e8fcfcc8606c0c1c9870e60b7a19f5828cb2fde0eb2cee4a40f1ad6d21746b41  images/fig2_agentic_misalignment.png
07c6690cbba22309d7143c1969df33d03765a6211899bceb682b22c2494b27f3  images/fig3_shutdown_sabotage.png
c2b0cf58fcca50dab80aa98865fd8e40304c9ffd05db1a008bd28863644f1539  images/fig4_timeline.png
85dcbde58df142cb1e77ccdeb5483741be1a8a239185b039c7a7521d8b46dd1c  research_sources/nd_errata.md
990a476187015eee67fb133091941c65fc2f62ad552327570f0b5bd5fee4af2e  research_sources/nd_falsification.md
25f29faa81b60199a1c809ced2f750a25a3d9aa420f3c3c5315b48c61f40251c  research_sources/nd_readme.md
6016787c448a345fb1192a12160b17c51ea5f78d8a4a615471ee1375c91f2483  research_sources/nd_results_didnt_go_our_way.md
6c55d5a514746226074145beabd58293ecb6ee5f3a496f14e7118e000f2c2ef7  research_sources/nd_v1.md
```

## Rules for this folder

- `original/` is never edited.
- Corrections go into REVIEW.md, or into later dated notes beside it.
- A later attempt by Kimi on the same question is a new folder, not an edit of this one.
