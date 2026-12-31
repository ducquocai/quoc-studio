# Script a repeated procedure

A fresh session remembers nothing, so it pays again for whatever this one had to work out. Make it a script.

## When

A procedure of several steps, or one command whose flags or environment took trial, that will likely be needed again:

- You found by trial how to run, debug or deploy something.
- You typed the same sequence a second time.
- `docs/agents/retro.md` or the docs give it only as prose and you followed it by hand.

Skip a one-off, a command that works as documented, and what a script or skill already covers (`../real-test/SKILL.md` step 2 accepts either).

Commit it in the current PR only when this task used the procedure, before the real test. Otherwise propose it in the report.

## Make it

1. Look first: `ls scripts`, the task runner, `retro.md`. Fix or extend what exists.
2. One script per procedure in the repo's `scripts/`, named for the action (`run-app`, `debug-app`, `deploy-staging`). It takes the changing parts as arguments, checks what it needs first, fails loudly and prints what it did.
3. No secret values in it; get them the way the project already does. A script never widens permission: release, delete and publish still wait for the owner.
4. Run it from a clean shell. It must work, and fail when its input is wrong. A deploy, release or delete is proven by a dry run or bad input; the live run waits for the owner.
5. Point to it where the next session looks: a `retro.md` entry under the area (`run`, `deploy`), with the command and the check `test -x scripts/<name>`. It stays while that check passes.

Done when the script and its pointer are committed and the report names them, or the report proposes it.
