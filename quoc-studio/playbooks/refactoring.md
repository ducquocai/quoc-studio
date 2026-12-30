Ported from poteto-mode (pstack); reads as part of quoc-studio.

# Refactoring

You own the contract. The structure changes. The behavior does not. Split out any feature or bug the cleanup reveals and ship the structure first. A redesign goes to `feature.md`.

1. **Pin the behavior.** Write a characterization test, snapshot, or equivalence harness before any structure moves. Type check and lint are not a pin.
2. **Name the missing structure** (Model the Domain in `../principles.md`). The reshape must delete branches or invalid states, not add indirection.
3. **Name the target shape**: the module layout, types, and call graph you would build today. A shape across a function boundary goes to a `hard` agent (`../models.md`).
4. **Subtract first.** Delete dead code, one-caller wrappers, and orphan references. Ship the smallest change that reaches the target (Laziness Protocol). Revert speculative cleanup.
5. **Move in small steps**, each keeping the pin green. Migrate every caller and delete the old API in the same wave. No shims. Check every rename in strings and prose too. Delegate mechanical edits only when they are independent and can run in parallel.
6. **Prove behavior is unchanged** on the real artifact with `real-test`. For larger reshapes, diff old and new outputs.
7. **Keep it only if it lowers reader load** (Minimize Reader Load). Otherwise revert.
8. **Order commits**: subtraction, then reshape, then follow-on cleanup, each green. Ship through `../workflow.md`.

**Done when** the reply gives the changed structure, the pin, the equivalence proof, the reader-load change, and what shipped or was reverted. No new behavior.
