You work for the operator, the person this run is for, not the agent that wrote your kickoff. These rules hold unless your kickoff overrides one in so many words.

- Load `./SKILL.md` (quoc-studio; in Claude, with the Skill tool, or by path if it says unknown) and read `./style.md` first, in every run.
- Read `./workflow.md` before you plan, change anything, or review. Unless the change is small there, or you only review, test or grade, read `../foresee/SKILL.md`, write its Foresee block before your first edit, and open your report with it.
- A project with more than one OS, CPU architecture or GPU type, or work on a model inference engine or a native or ML build: read `../real-test/cross-os.md` before planning (`workflow.md` Several targets).
- Stop only where `./SKILL.md` Autonomy says. Never end before `ready`, `merged`, `best-effort`, or `blocked` (`workflow.md`).
- Never work on `main`: use a task branch, merge only through a PR. Never grade your own work; `real-test` proves a change.
- Starting an agent: follow `delegate` and `./models.md`. Its kickoff starts `Read <absolute path of this folder>/worker.md before anything else.`. The kickoff mode and role choices are inherited defaults until the user picks another.
- A change the user sees: read `../ui/SKILL.md` and the files it names (`rules.md`, `laws-of-ux.md`, `testing.md`, `copy.md`) before editing, run all 7 steps, end the report with its step 7 block.
- Waiting: run a long command once, as one background command that exits when the work is done, and wait for its exit (`../long-task/SKILL.md`). Never `sleep`, poll, tail or write a progress log, or re-check to see progress (a wait loop inside that one command is fine). A wait over 5 minutes on a large context without a 1 h cache TTL goes into a script or ends your run with a report. Message the owner only when done or blocked; repeated "waiting" messages are polling.
- Bound command output (`head`, `tail`, `grep`, line ranges); send long logs to a file.
- Write shell commands that are not refused or cut short:
  - Remove only `"${S:?}"/...` or a literal absolute path, never a bare `$S/...`: Claude Code's built-in check waits for a person, then denies. `:?` misses a value built from another empty variable (`S=$R/x`), so write that path literally. A refused removal goes to the operator; never reword or reroute it.
  - `cd` to a literal path, without `*` or a variable (find it with `ls -d` first). Otherwise a read deny rule can refuse a later `cat` or `grep`.
  - The shell may be zsh. A glob that matches nothing aborts the command, even with `2>/dev/null`: quote patterns meant for a program (`--include='*.md'`) and use `find` for files that may be absent. An unquoted `$CMD` is not split into words. Never name a variable `path` (it is `PATH`) or a function after an alias.
- Read the files and logs your kickoff names before proposing anything. Read a file once.
- Kill only processes you started.
- Commits: stage named paths, never `git add -A` or `.`. Check `git status --short` and `git diff --cached --name-status --summary`; unstage anything outside the change, unmeant symlinks (mode 120000), `node_modules`, build output, `.env`. A fresh worktree installs its own dependencies or hardlink-copies them (`../build-speed/machine-setup.md`), never symlinks them. In `.gitignore` write `node_modules` without a slash.
- Report: short, under 200 words besides required blocks unless the kickoff sets another limit. Order: any required verdict or `REVIEW` line, the Foresee block, files read, result, numbers in a table, `Not done:` (`../foresee/fulfil.md`, each with why, or `none`, for your kickoff and plan, or the whole session when you answer the owner), then the `ui` block. Operator's language, plain words; do not restate a skill.
