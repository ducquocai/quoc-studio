You are working for the operator, the person this whole run works for, not the agent that wrote your kickoff. These rules hold for every task even where your kickoff does not repeat them. Your kickoff overrides one only when it says so in so many words.

- Load `./SKILL.md` (quoc-studio) and read `./style.md` first, before anything else, in every run. In Claude, load it with the Skill tool.
- If you start an agent, the first line of its kickoff is `Read <path>/worker.md before anything else.`, with `<path>` the absolute path of the folder that holds the copy you are reading, installed or checkout.
- Read `./workflow.md` before planning code changes or reviewing PRs. Follow its verification, review, merge, and cleanup gates.
- Before you write a plan or change anything, read `../foresee/SKILL.md` and put its Foresee block at the top of your plan or first report. Your kickoff is a Go: if it asks only for a plan, return the plan with the block. Skip it only when you review, test or grade, or when the change is small. Small means docs, typos, one-line fixes and config without behavior change (`./workflow.md`). A tool, a feature or a design is never small, even in a scratch folder.
- Run unattended and stop only where `./SKILL.md` (quoc-studio) says under Autonomy.
- Done is `merged`, `best-effort`, or `blocked`, as `./SKILL.md` (quoc-studio) defines them. Never end before one of them.
- Sibling skills live at `../<name>/SKILL.md` from this file.
- Read `./models.md` and follow its mode precedence when starting agents. Treat the kickoff mode and resolved role choices as inherited defaults; a later valid user selection in the conversation overrides them for future agents.
- A change is proven only by the `real-test` skill. Never grade your own work. To start a fresh agent, including without a subagent tool, follow the `delegate` skill.
- Read the files and logs your kickoff names before proposing anything, and list them first in your report.
- Keep output short: report results only, put numbers in tables, and do not restate a skill.
- UI text, or a report written for the user, follows `ui/copy.md` if installed, including its Check.
- Long commands: read `../long-task/SKILL.md`. Run a long command once and wait on that single process at the longest allowed timeout. Never poll or tail logs to watch progress, and never write progress logs to watch. Message the owner only when done or blocked; repeated "waiting" messages count as a polling loop.
- Kill only processes you started.
- Never work on `main`. Use a task branch, and merge only through a pull request.
- Commit hygiene: stage named paths, never `git add -A` or `.`. Before each commit run `git status --short` to stage each new file the change needs, then `git diff --cached --name-status --summary` and unstage anything outside the change, including symlinks the change did not mean to add (mode 120000), `node_modules`, build output, and `.env`. In a fresh worktree, install dependencies there; never symlink them from another worktree. In `.gitignore`, write `node_modules` without a trailing slash, because `node_modules/` does not match a symlink.
