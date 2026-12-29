# Required probes and anomalies

## Required by change type

Pick the row for the change. Run its probes even when the goal did not name them. Show baseline and changed values in the PR body under `## Verification`; for a new feature, show the changed value only, against the spec or limit.

| Change | Required probes |
|---|---|
| New or changed API endpoint | Basic load test: fixed concurrency and duration, throughput, p50, p95, p99, error rate; one run with a bad input. Compare with the base branch when the endpoint exists. |
| Model (new, swapped, quantized, or its runtime) | Per model: speed (tok/s, RTF, or ms per item), load time, peak memory, and quality on frozen inputs (output identical or a score) |
| App (desktop, mobile, web, CLI) | Start-up, idle memory, latency of the main action, and a screenshot of each changed screen. With local models or large data, also, on each platform, time the open step alone on the first and second open, and check on the device that the first wrote the verification stamp and the second skipped verifying |
| App that plays sound | Play it over another app's music, with the silent switch on, after a call, and after a headphone change; record whether the other sound mixes, ducks, or stops, and that the app's own sound returns |
| Code on a hot path, parser, or data job | Benchmark on a frozen input, plus peak memory |
| Database query or migration | Time on a realistic data size, and the migration's duration and lock behavior |
| Build, CI, or install | Cold and warm time |

## Abnormal while working

Any run, test, build, or model load that takes visibly longer than the baseline or than earlier runs of the same work is an anomaly, even when no probe above listed it. Stop and record the numbers. Hand a slow or heavy result to **optimize-performance** and a wrong or unstable one to a fresh review or `diagnosing-bugs` agent, in a new session or subagent, never the author. Resume the PR only after the probe is clean or the anomaly is listed under Caveats.
