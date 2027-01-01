---
name: fix-loop
description: Use before the first edit of a code change, after its plan if any, when the work adds a new mechanism, and before the first real test or a user hand test.
---

# Fix loop

Prevent rounds. A fix round waits 10 to 30 minutes. Target zero fix rounds per PR. Steps 1 to 4 run before the first gate.

## Steps

1. **Contract check, once the plan exists, or before the first edit when there is none.** For each behavior the change adds (data read, data sent, when it acts), grep `docs/adr/` and `CONTEXT.md` and write each hit as "ADR n says X; the change does Y". A conflict holds only that mechanism and goes to the user, or to a new ADR (`../decision-gate/SKILL.md`, format in `../quoc-studio/domain-docs.md`), before code. Done when every touched ADR is named, or the grep terms that found none are listed, for every mechanism planned or added. **Decision logic** (several inputs, or a fixed bug came back): run [shift-left.md](./shift-left.md) before editing.
2. **Preflight, once.** Run each probe below. Done when no row is unknown, and each failure is fixed or already reported to the user with the work that continues without it.
3. **Reproduce it yourself.** Before asking the user to test (unless they are already waiting to try it: `../quoc-studio/workflow.md` Gate order), drive the real artifact (`../real-test/cross-os.md` for a cross-OS app) and reproduce each reported symptom. The verdict stays with `real-test`. Done when every symptom has a recorded reproduction, or a stated reason only a physical device or the user's own data can show it.
4. **Sweep before the first gate.** List the failures that cost rounds before: docs that disagree with the code, a source file over the `AGENTS.md` size limit, an ADR conflict, a flaky case, a symptom not reproduced. Check each against the whole diff now and paste the checklist into the reviewer brief. Done when every item is checked or marked not applicable.
5. **Fix by class, in one batch.** Open items are user reports, review blockers, nits, and flaky cases. For each failure, search the whole diff for the same class and fix all instances, so a reviewer finds none left. Then run local checks, one real test, and one review. Done when the open list is empty or each leftover has a reason.
6. **Know what a `PASS` covers.** After a `PASS`, a later commit keeps it only as `../real-test/SKILL.md` step 6 allows: a review fix with no behavior change the test exercised, and the new `REVIEW` says so. A moved function counts as behavior. Done when each later commit is marked covered or rerun.
7. **One hand test per batch**, only for checks left after [try-first.md](../real-test/try-first.md). One message: the build or process id, numbered actions each with its expected result, and all results asked at once. Done when each case has its pass condition.
8. **Close out.** Open the PR as soon as a `PASS` covers the head, without waiting to be asked. After each gate, write the head SHA, open items, and decisions to a note file, and re-read it after each compaction. End every turn with the PR state (none, open, ready, merged) and the next gate. Done when the last line names both.

## Preflight probes

| Area | Probe | On failure |
|---|---|---|
| Push | `gh auth status`; scopes include `workflow` when the diff touches `.github/workflows` | Tell the user now; keep working locally |
| New worktree | Time the first install and build; follow `../build-speed/SKILL.md` | Share caches before the first gate |
| Test machine | Run a harmless command on the real-test host (for Windows, PowerShell from WSL) | Fix the path before any test is written |

## Output

Report the fix-round count and the PR state.
