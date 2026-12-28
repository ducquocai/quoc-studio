---
name: code-literature-review
description: Use for a design, library, runtime or method choice that other projects also solve. Skip small changes, bug fixes with a known cause, and patterns this repo already has.
---

# Code literature review

Adapt, do not copy. Skip it for a small change, a bug with a known cause, or when level 0 (`grep` of this repo) finds the pattern.

## Terms

- **Source of truth**: code at a pinned commit SHA. Docs and DeepWiki are leads; code beats them. For the no-library approach, stdlib source or docs and this repo's code count.
- **Light mode** (default): at most 3 candidates (one is the no-library approach), at most 4 files read, each at most 200 lines, no clone.
- **Full mode**: up to 5 candidates, sparse shallow clone allowed. Only when the choice is hard to reverse or light is inconclusive.

## Run mode

Run the review in a subagent (`../delegate/SKILL.md`). Brief it with the question, this skill's path, and the limit: only the table, decision, weaknesses, and mode, at most 250 words. The parent never reads clone output.

## Steps

1. **Write the question.** State the decision, constraints, and your no-research approach. Done when written.
2. **Pick candidates** within the mode's cap. Favor maintained projects, found with `gh search repos '<topic>' --sort stars --limit 10`. Done when each candidate has a reason.
3. **Pin and check the cache.** Per project candidate, pin `sha=$(gh api repos/<o>/<r>/commits/HEAD --jq .sha)`. Notes live at `${XDG_CACHE_HOME:-$HOME/.cache}/code-literature-review/<owner>__<repo>/<sha>.md`, small text only. Same SHA: reuse. Different SHA: re-read only the paths the notes name. The no-library approach is not cached. Done when each project candidate is a hit or a miss.
4. **Collect evidence, cheapest first.** Move down only when needed. Read only; never run their code. Work in a scratch folder, not in this repo.

   | Level | Use for | How | Trust |
   |---|---|---|---|
   | 0 | This repo and installed dependencies | `grep` | Source of truth |
   | 1 | Orientation | Tree filtered by keyword (command below), then the README or architecture file as in level 2 | Source of truth |
   | 1b | Optional lead | DeepWiki `ask_wiki_question` (`repoName`, `question`). On an error such as HTTP 429, or when it names paths missing from the tree, skip it and say so | Lead only |
   | 2 | One symbol, one file | `gh search code '<symbol>' --repo <o>/<r>`, then `gh api "repos/<o>/<r>/contents/<path>?ref=$sha" -H "Accept: application/vnd.github.raw"` | Source of truth |
   | 3 | Many files, tests, history (full mode) | `git clone --quiet --depth 1 --filter=blob:none --sparse <url> <dir>`, then `git -C <dir> sparse-checkout set <path>` | Source of truth |

   ```
   gh api "repos/<o>/<r>/git/trees/$sha?recursive=1" --jq '.tree[].path | select(test("<keyword>";"i"))'
   ```

   Done when each project candidate has code evidence at a SHA, and the no-library approach has stdlib source or docs plus this repo's code.
5. **Extract the approach, not the code.** One row per candidate: approach, evidence (`file:line @sha`), alternatives it rejected, strengths, long-term cost (upgrades, scale, lock-in), fit. Mark gaps `unknown` and say how you tried; such a project cannot be chosen. Never invent evidence. Done when no cell is empty.
6. **Save notes.** Write findings to the cache path with the SHA and date. Done when each project's file exists.
7. **Decide.** Pick the smallest adaptation that ages best; check the license per `../law/rules.md`. Source longevity claims; if inconclusive, say how to verify locally. Done when the choice and each rejection reason are written.
8. **Report weaknesses.** One line per reference weakness shown with evidence, handed to `optimize-performance` if this project would inherit it. Done when each is listed or `none found` is written.

## Report

One table from step 5, the decision, the weaknesses, and the mode that ran, in at most 250 words.
