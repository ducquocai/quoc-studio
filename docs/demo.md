# Demo

[Back to README](../README.md)

Real runs in Claude Code on a small bill-splitting app made for this demo, with Sonnet 5.5 as the main model. Times and list-price costs are from one run each, so yours will differ.

## Fix a bug: 7 minutes, $0.79

```
/quoc-studio python -m splitbill 100 an binh chi prints 33.33 three times,
so we collect 99.99 and someone is always a cent short. Fix it.
```

It reproduced the bug, fixed it on a task branch, then started three more agents:

| Agent | What it reported |
|---|---|
| Tester | Ran the command line on the fix and on `main` and recorded the outputs |
| Grader | In 1,400 command-line cases, `main` got 1,105 sums wrong and the fix got 0 |
| Reviewer (Opus) | No blockers, 6 minor points |

```
$ python -m splitbill 100 an binh chi
an: 33.34
binh: 33.33
chi: 33.33
```

It also listed one problem it left alone (a repeated name still loses money) and one side effect of the fix (`nan` as the total now ends in a Python error instead of printing `nan`). The demo repo had no GitHub remote, so it stopped before merge and said so.

## Plan a feature: under 1 minute, $0.10

```
/quoc-studio I want to add tips to splitbill, for example --tip 10%.
Plan it first, do not write code yet.
```

No code changed. The plan found that `--tip 10%` was being counted as two extra people, listed edge cases, and ended with three questions, each with a recommendation. One of them:

> Fix rounding without a tip too? Today 100 split three ways totals 99.99. I recommend yes, though one person's share changes to 33.34.

## Review a branch: under 1 minute, $0.14

```
/quoc-studio Review the branch feature/saved-groups against main. Do not change the code.
```

The branch added saved groups with no tests for them. The 2 existing tests passed. The answer started with "Don't merge `feature/saved-groups` yet" and gave three blockers, each with what it measured:

| Blocker | What it saw |
|---|---|
| A group name can point outside `data/` | `"../escaped"` wrote a file outside `data/` |
| Adding the same person twice makes the bill come up short | Splitting 90 collected 67.50 |
| You cannot create a group with `add_person` | A new group name raised `FileNotFoundError` |

The diff was one small file, so the main model (Sonnet) reviewed it without starting a separate reviewer, and it said so.

## On real pull requests

This repository is built with these skills. In [PR #47](https://github.com/ducquocai/quoc-studio/pull/47) the comments show a review with 2 blockers, the fixes, a failed test, and the final `PASS`.
