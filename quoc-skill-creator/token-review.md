# Token review

Run after a skill's first real run. Input: the session transcript or each agent's token count. Output: a table of savings with tokens before and after, each kept or rejected. Try these in order, cheapest change first:

1. **Batch findings** as `../quoc-studio/workflow.md` Rounds says: N blockers are one fix commit, one check per blocker, one grader pass. Dependent findings share the batch.
2. **Merge agents with the same input**, except the tester, grader, and reviewer, which `real-test` and `models.md` keep separate. One agent reads the material once and answers every question; do not start a second agent for the same files.
3. **Script what is deterministic:** counting, grep, hashing, diffing, budget checks, building a table or a packet. The script prints the result; an agent reads only that.
4. **Pass paths and packets, not logs** (`delegate` step 6). Read each file once.
5. **Re-checks resume** within the `delegate` limit.
6. **Drop steps** that changed no result in the run, and use the cheapest model row within `models.md` that still passes.

Keep a saving only if the real test still passes and no merge gate, review, or grader is lowered. Put the table in the PR.
