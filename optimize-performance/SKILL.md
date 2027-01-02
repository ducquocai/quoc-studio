---
name: optimize-performance
description: Profile each step, then hunt a 10x or 100x gain in the slowest step before small tuning, without changing results. Use for any speed, latency, throughput, memory, or cost task, and when a review claims a performance gain.
---

# Optimize performance

Measure first, aim for 10x or 100x before a few percent, change one thing at a time, protect correctness. Rules and report: `details.md`. Area targets: `areas.md`. Structural waste and claims: `ten-x.md`.

Verifying a claim? Run steps 1 and 2 on its supplied setup and reference, then compare its candidate and reference as in `details.md`. Confirm each ran; report claim, gain, and gate without changing either.

## Steps

1. **Pick dimensions**: time, memory, size, cost, result quality, scaling with input size. Pick primary metric and direction; set guard limits for other applicable dimensions. Mark unaffected ones `n/a: <reason>`. Ask about unknown hardware, workload, or budget.
2. **Freeze the test**: workload, inputs, seeds, hardware, metrics, guard limits, correctness gate, setup and output work. Include cold and warm runs, the bad conditions users meet (heavy load, cold cache, slow disk) beside idle, and latency p95 and p99 where applicable; otherwise mark `n/a: <reason>`. Check machine load before any timing and say when numbers are noisy. Confirm correctness; Where the full set is slow, "baseline" and "frozen workload", here and in `details.md`, mean the quick check (`../quoc-studio/workflow.md` Smallest part first) until the final comparison. Measure a repeatable baseline that passes the gate, and keep the original build. Run the full set only at the end, in one comparison of original and final, interleaved as in `details.md`. Claim checks keep the supplied workload.
3. **Profile and check runtime**: profile original steps, check the target (`details.md`), then check runtime. Check the target; reprofile after a runtime change. Rank impact; show shares only for additive metrics.
4. **Hunt 10x first**: before looping on a step, answer every waste question in `ten-x.md` and read its area row. Done when each question has an idea or `none: <reason>`.
5. **Loop on the highest-impact step** not at its stop point. Iterate on the smallest part and the quick check of `../quoc-studio/workflow.md` Smallest part first. Record the small build's time before looping; if slow, use `../build-speed/SKILL.md`. Quick results and target checks are provisional until the whole app is built, once, after all steps stop or the target looks met, and passes the comparison of `details.md` on the full frozen set; if it fails, bisect the kept changes:
   1. One hypothesis, one change; structural ideas from step 4 before tuning.
   2. Rebuild and confirm the changed code ran.
   3. Compare candidate and baseline as in `details.md`.
   4. Apply the acceptance rule; check the target if kept, otherwise revert and record why.
6. **Done rule**: measure every applicable dimension before and after. Finish when every step stops. After a step stops, reprofile and take the next step from step 4. Under 10x end to end, follow `ten-x.md` Under 10x.
7. **Report**: state each gain as `ten-x.md` Claim says; end with `Caveats` for anything not measured or optimized.
