Ported from poteto-mode (pstack); reads as part of quoc-studio.

# Principles

The first five have full text below.

| Principle | Applies when |
|---|---|
| Laziness Protocol | Refactoring, sizing a diff, or tempted to add layers |
| Encode Lessons in Structure | Writing the same instruction twice |
| Test Behavior, Not Implementation | Writing, changing, or keeping a test |
| Attack the Premise | Two fixes sharing one premise failed one gate |
| Hard Parts Inside | Anything a person uses: a screen, a setting, a command |
| Foundational Thinking | Before writing logic |
| Redesign from First Principles | Adding a requirement to a design |
| Subtract Before You Add | Sequencing an addition or rewrite |
| Minimize Reader Load | Code that is hard to trace |
| Outcome-Oriented Execution | Planned rewrites and migrations with phases |
| Experience First | Product, UX, or scope tradeoffs |
| Exhaust the Design Space | A decision with no precedent |
| Build the Lever | Non-trivial work |
| Model the Domain | Stateful or heavily branching logic |
| Boundary Discipline | Wiring validation or error handling |
| Type System Discipline | Designing types or signatures |
| Make Operations Idempotent | Steps that may crash and retry |
| Migrate Callers Then Delete Legacy APIs | A new internal API with old callers |
| Separate Before Serializing Shared State | Concurrent writers to one target |
| Prove It Works | Before declaring done |
| Fix Root Causes | Debugging |
| Sequence Verifiable Units | Multi-step work and commit stacks |
| Explain the Number | Trusting or reporting a measured number |
| Guard the Context Window | Context filling up |
| Never Block on the Human | Tempted to ask about reversible work |

## Laziness Protocol

Bias toward deletion and the smallest change that solves the problem.

- **Consolidate decisions.** Do not repeat the same choice in several places. Put it behind one source of truth and pass the result as a simple flag.
- **Minimize the diff.** Make the smallest change that solves the problem. Fewer lines beat "elegant" boilerplate.

## Encode Lessons in Structure

When you write the same instruction a second time, or see a recurring correction, encode the rule as a lint, metadata flag, runtime check, or script instead of more text.

If the lesson needs judgment and cannot be encoded, make the instruction more prominent and add an example of the failure mode.

If the fix is structural, use only the structural fix. The instruction is the symptom.

## Test Behavior, Not Implementation

A test is a claim about what users of the code can observe through its interface: return values, errors, state they can read back, and effects on outside systems. Private helpers, internal call order, and intermediate data are implementation.

Judge each test against two imagined edits:

- **Break the behavior** (a wrong value, a skipped or doubled effect). If the test still passes, it proves nothing. The usual causes are a loose assertion, an expected value computed by the code under test, and an assertion on data the test built itself.
- **Change the internals** and keep every observable result. If the test fails, it is pinned to the implementation.

Keep a test that catches the first edit and survives the second. Rewrite or delete the rest. Drive the code through its public interface with a concrete input, and derive the expected value from the requirement. What an external service receives is behavior. A call to an internal helper is not. Pair "this never happens" with a case where it does happen. Assert the error type that callers branch on, not the message.

## Attack the Premise

When two or more fixes that share one premise have failed the same gate, suspect the premise, not the fixes.

- Write the premise down: the one sentence every failed fix assumed.
- Test it before the next fix. Find an observation that would come out differently if the premise were false, and make it. Look at how the failures are distributed, not only at how large they are.
- If the evidence contradicts the premise, look for what the failures share that it did not predict. If one part always lands on the losing side, change what puts it there instead of adding a mechanism that cleans up after it.

Do not start the next fix before the premise is written down and tested.

## Hard Parts Inside

The program carries the complexity, so the person uses it without learning how it works. A feature is done when someone on their first run reaches the result without help.

- **Decide for them.** Pick a value from the data or a good default before adding a setting. A setting earns its place when users really want different results, not when the author is unsure.
- **Show the outcome, not the machinery.** Thresholds, warm-up steps, and internal states stay out of the main view. Say what the person gets or must do now. Example of the failure: a screen counts down its own calibration and the user asks what the number means. "Getting ready" with a progress bar is enough.
- **Keep results.** What a run produced stays findable after the person leaves the screen. Storing something new is a product change, so ask first.
- **Hide, do not lie.** Show every failure that affects the result, in the person's words, with the next step if there is one. Internal details go to the log.
