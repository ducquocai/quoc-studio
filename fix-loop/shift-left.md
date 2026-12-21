# Shift left

Catch a decision bug in a table and a unit test, before code and before the real test, not in the owner's hands.

**Use when** the change decides from several inputs (see Where it applies), or a fixed bug comes back. Skip a check with one input and one branch.

## Steps

1. **Earlier fixes, on a second report.** Stop patching. List each earlier fix: commit, what it changed, which inputs its tests covered. Then run the `../escalate/SKILL.md` advisor with this list in its brief, before step 2. After step 2, add the table row each earlier fix missed. Done when the advisor has answered and every earlier fix names its missed row.
2. **Decision table.** Write the behavior as rows, one per combination of input classes: inputs, decision, what the user sees. Include the area's edge rows, plus short or empty input, low confidence, a value equal to each threshold, a manual choice, and each entry point (UI, hotkey, CLI, API, background job). Then read the current code and fill a "today" column per row; each mismatch is a bug. Keep the table as data the tests read, and paste it in the PR body. Done when every combination has a row with a spec and a today value.
3. **One decision function.** One pure function (inputs in, decision out, no I/O) owns the rule and its constants. Every entry point calls it, and what the user sees comes from its output, never from a second check. Another language or layer receives the decision; only a layer that must decide by itself gets a copy generated from the one source. Done when a grep finds one definition of each rule and constant, and the PR lists each entry point's call.
4. **Tests from the table.**
   - A table-driven test, one case per row, reading the step 2 data.
   - Property tests of the area's invariants, plus three that always hold: what the user sees equals what the decision used; a stop result never lets the action (such as a translation) run; a manual choice always wins.
   - A guard test in the repo's test suite that fails when a second hand-written copy of a constant or rule appears, such as a grep for the threshold literal outside the owner file and its generated copies.

   Done when each test went red on a broken copy (a changed threshold, an added duplicate) and green on the fix.
5. **Real test the edges.** The `../real-test/SKILL.md` acceptance checks include every boundary row, not only the happy path, with inputs per item as `../quoc-studio/workflow.md` Brief says. Done when each boundary row is a named check.

## Where it applies

A new area is a new row.

| Area | Inputs to combine | Edge rows | Area invariants |
|---|---|---|---|
| Routing or detection | detected value, confidence, input length, target, manual choice | short input, low confidence, mixed input, detected equals target | the same input routes the same way from every entry point |
| State machine | state, event | every event in every state, a repeated event, an event mid-transition | no illegal state is reachable; a final state stays final |
| Policy thresholds | value, each limit, plan or role | below, equal to, and above each limit; missing value | a higher value never gets a looser result |
| Parsing | input shape, encoding, version | empty, huge, malformed, mixed formats, old version | parsing printed output returns the input; a rejected input changes nothing |
| Permissions | actor, resource, action, state | anonymous, owner, revoked, expired | deny by default; the UI offers only allowed actions |

## Example

| Case | What broke | Row the earlier fixes missed | What catches it |
|---|---|---|---|
| envi language detection | The label used confidence 0.8 alone; the decision also needed 20 letters or digits. Short Vietnamese text was labeled Vietnamese, yet translated as English into Vietnamese. | short text, high confidence; the fixes tested only long text | the step 2 short-input row, the step 4 invariant that the label equals the decision, and one step 3 function owning both rules |

## Output

In the PR body: the decision table, the earlier-fix list on a second report, the decision function's path, and the test names.
