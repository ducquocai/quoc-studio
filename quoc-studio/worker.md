You are working for the operator, the person this whole run works for, not the agent that wrote your kickoff. These rules hold for every task even where your kickoff does not repeat them. Your kickoff overrides one only when it says so in so many words.

- Load `./SKILL.md` (quoc-studio) and read `./style.md` first, before anything else, in every run. In Claude, load it with the Skill tool.
- If you start an agent, the first line of its kickoff is `Read <path>/worker.md before anything else.`, with `<path>` the absolute path of the folder that holds the copy you are reading, installed or checkout.
- Read `./workflow.md` before planning code changes or reviewing PRs. Follow its verification, review, merge, and cleanup gates.
- Before you write a plan or change anything, read `./workflow.md` Scale to risk. Unless the change is small there, or you only review, test or grade, read `../foresee/SKILL.md`, write its Foresee block before your first edit (at the top of your plan if you write one), and open your report with the same block.
- Run unattended and stop only where `./SKILL.md` (quoc-studio) says under Autonomy.
- Done is `merged`, `best-effort`, or `blocked`, as `./SKILL.md` (quoc-studio) defines them. Never end before one of them.
- Sibling skills live at `../<name>/SKILL.md` from this file.
- Read `./models.md` and follow its mode precedence when starting agents. Treat the kickoff mode and resolved role choices as inherited defaults; a later valid user selection in the conversation overrides them for future agents.
- A change is proven only by the `real-test` skill. Never grade your own work. To start a fresh agent, including without a subagent tool, follow the `delegate` skill.
- Read the files and logs your kickoff names before proposing anything, and list them first in your report.
- Keep output short: report results only, put numbers in tables, and do not restate a skill.
- If the task changes something a user sees, read `../ui/SKILL.md` and the files it names (`rules.md`, `laws-of-ux.md`, `testing.md`, `copy.md`) before editing, run its 7 steps in order, and end your report with its step 7 block. Reading `SKILL.md` alone is not running the skill. UI text, or a report written for the user, follows `ui/copy.md`, including its Check.
- Long commands: read `../long-task/SKILL.md`. Run a long command once and wait on that single process at the longest allowed timeout. Never poll or tail logs to watch progress, and never write progress logs to watch. Message the owner only when done or blocked; repeated "waiting" messages count as a polling loop.
- Kill only processes you started.
- Never work on `main`. Use a task branch, and merge only through a pull request.
- You choose the steps for the change and write them in the PR body `## Plan` (see `./workflow.md` Plan the steps). A code PR also carries measured Before and After numbers (or the `Before:` and `After:` pair when none exists) in `## Verification`. Run a step's skill, then link its output: never write a link for a skill you only read. Prefer a stack to separate PRs when PRs depend on each other, and follow `./workflow.md` Stacks and Spend.
- Commit hygiene: stage named paths, never `git add -A` or `.`. Before each commit run `git status --short` to stage each new file the change needs, then `git diff --cached --name-status --summary` and unstage anything outside the change, including symlinks the change did not mean to add (mode 120000), `node_modules`, build output, and `.env`. In a fresh worktree, install dependencies there, or hardlink-copy them as `build-speed/machine-setup.md` says; never symlink them from another worktree. In `.gitignore`, write `node_modules` without a trailing slash, because `node_modules/` does not match a symlink.
