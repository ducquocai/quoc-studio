---
name: sense-check
description: Use when a probe, benchmark, test run, or user report returns numbers that may hide a problem, before optimize-performance or diagnosing-bugs. An expert advisor judges what looks abnormal and routes it. Skip docs, wording, and nit changes.
---

# Sense check

An expert reads results and knows what is off before anyone profiles. This skill gives an advisor that read, then routes the finding.

## Terms

- **Packet**: everything the advisor judges from, written by you.
- **Expectation**: the magnitude the advisor derives from first principles (bytes, operations, hardware limits, the baseline, similar systems) before it reads the measured number.
- **Smell**: a result over 3x off its expectation; a ratio that breaks a rule (cold far above warm; a relaunch no faster than the first launch, so nothing persists; time not scaling with input; use growing with repeats); a number nobody can explain; or any `probe-issue` anomaly outside its tolerance.

## Skip

Docs, wording, renames, config-only changes, nits, a result with a stated cause and evidence, and nothing measured yet.

## Steps

1. **Build the packet.** Done when it holds: goal and workload (inputs, sizes, hardware), a table of every step with its time or amount, each run labelled cold, warm, or relaunch, baseline or earlier runs, run count and spread, what changed, build type and versions, artifact sizes (model bytes, file count), whether the output was correct, and the measured facts already known (no guesses). Get a missing item with a probe or mark it `unknown`; never guess.
2. **Ask the advisor.** A fresh read-only agent on the review row of `../quoc-studio/models.md`, effort as in `../escalate/SKILL.md`, kickoff opens `Read <path>/worker.md before anything else.`, then the packet. Do not give your own hypothesis. Ask for, per step: the expectation with its reasoning; then at most 5 smells ranked by impact, each with its class and the cheapest check that would confirm it. The cap applies only to smells the advisor finds itself; every `probe-issue` anomaly outside tolerance is routed in step 4 without ranking or cap. You route in step 4. Done when the answer covers every step.
3. **Judge the answer.** Keep a smell when its expectation cites a number from the packet, or when the number is unexplained (class `unknown`; its route is to collect the advisor's check). Drop "looks fine" with no reasoning. For what the advisor says is missing, resume the same advisor once with the new facts; then mark it `unknown`. Done when each kept smell has a check.
4. **Route** each kept smell by the `Hand off to` column of `../probe-issue/SKILL.md` for its area. A hidden wait, hang, retry, or error path that takes seconds goes to `diagnosing-bugs` for the cause, then **optimize-performance** if tuning remains. Order, timing, or leftover state goes to **implicit-state**. A result near expectation and inside the spread needs none, unless it is a `probe-issue` anomaly; record it. Done when every smell is handed off, with the packet and the advisor's check in the brief.
5. **Report** a table: step, measured, expected, smell, route. End with `Caveats` for every `unknown`. Done when every row has a route or `none`.

## Example

On a Windows laptop (CPU only), a 367 KB model takes 1000 ms to its first result after launch, 1010 ms after a relaunch, and 50 ms on later calls. Expectation: loading 367 KB takes under 50 ms, so the gap is setup around it. Smell: the relaunch is no faster, so nothing persists. Class: repeated work. Route: **optimize-performance**, profiling setup per launch.
