---
name: sense-check
description: Use when a probe, benchmark, test run, or user report returns numbers that may hide a problem, before optimize-performance or diagnosing-bugs. An expert advisor judges what looks abnormal and routes it. Skip docs, wording, and nit changes.
---

# Sense check

An expert reads results and knows what is off before anyone profiles. This skill gives an advisor that read, then routes the finding.

## Terms

- **Packet**: everything the advisor judges from, written by you.
- **Expectation**: the magnitude the advisor derives from first principles (bytes, operations, hardware limits, the baseline, similar systems) before it reads the measured number.
- **Smell**: a result over 3x off its expectation; a ratio that breaks a rule (cold far above warm; a relaunch no faster than the first launch, so nothing persists; time not scaling with input; use growing with repeats); or a number nobody can explain.

## Skip

Docs, wording, renames, config-only changes, nits, a result whose cause is already known, and one number with no scale (get the packet first).

## Steps

1. **Build the packet.** Done when it holds: goal and workload (inputs, sizes, hardware), a table of every step with its time or amount, baseline or earlier runs, run count and spread, what changed, artifact sizes (model bytes, file count), and what is already known. Get a missing item with a probe or mark it `unknown`; never guess.
2. **Ask the advisor.** A fresh read-only agent on the review row of `../quoc-studio/models.md`, effort as in `../escalate/SKILL.md`, kickoff opens `Read <path>/worker.md before anything else.`, then the packet. Do not give your own hypothesis. Ask for, per step: the expectation with its reasoning, then the smells ranked by impact, then per smell: class, the cheapest check that would confirm it, and the route. Done when the answer covers every step.
3. **Judge the answer.** Keep a smell only when its expectation cites a number from the packet. Drop "looks fine" with no reasoning. Get what the advisor says is missing, one extra round at most; then mark it `unknown`. Done when each kept smell has a check and a route.
4. **Route** by class:

| Class | Route |
|---|---|
| Slow but correct, with more work than needed: repeated work, cache miss, contention | **optimize-performance** |
| Hidden wait, hang, retry, timeout, or an error path that takes seconds | `diagnosing-bugs` for the cause, then **optimize-performance** if tuning remains |
| Wrong result, or drift between runs or builds | `diagnosing-bugs` |
| Depends on order, timing, or leftover state | **implicit-state** |
| Near expectation and inside the spread | none; record it |

   Done when every smell is handed off, with the packet and the advisor's check in the brief.
5. **Report** a table: step, measured, expected, smell, route. End with `Caveats` for every `unknown`.

## Example

A 367 KB model takes 1000 ms to its first result and 50 ms after. Expectation: loading 367 KB is under 50 ms, so the gap is setup around it. Smell: a relaunch is no faster, so nothing persists. Class: repeated work. Route: **optimize-performance**, profiling setup per launch.
