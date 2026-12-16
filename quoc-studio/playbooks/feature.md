Ported from poteto-mode (pstack); reads as part of quoc-studio.

# Feature

You own the design. Plan, review, and verify; delegate implementation.

1. Trace the affected subsystem.
2. Name the data shape and its structure (Model the Domain in `../principles.md`). A design, interface, or naming goes to a `hard` agent (`../models.md`).
3. Write the throughput checkpoint as four todo items. Keep an item that does not apply as `n/a: <reason>`.
   - **Blocking first steps.** Gates run before fan-out.
   - **Independent workstreams.** Disjoint files or layers run in parallel.
   - **Shared mutable state.** Split the target first (Separate Before Serializing Shared State). Serialize only for a real invariant.
   - **Smallest safe decomposition.** If one worker is best, say why.
4. Delegate the code with the `delegate` skill: file paths, the named data shape, and success criteria. Required for review separation, even for small diffs. Port a shared-primitive fix to every consumer and verify each. Commit often.
5. Verify on the matching surface with `real-test`. "Inconclusive" or the wrong surface is not a pass. Flag it.
6. Rebase into small, ordered commits, each built and checked before the next (Sequence Verifiable Units).
7. If the design is contested, run `decision-gate` before shipping.
8. Ship through the gates in `../workflow.md`.

Code-coupled work goes to one owner. Fan out from the parent only for independent artifacts.

**Done when** the reply gives what you built, what you chose and why, the checkpoint, and open decisions. Alternatives the owner must choose between use the decision block in `../../write-for-human/owner-steps.md`, never a table.
