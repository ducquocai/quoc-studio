# Script a repeated procedure

A fresh session remembers nothing, so it pays again for whatever this one had to work out. Make it a script.

## When

- You found by trial how to run, build, test, debug or deploy something, such as which flags, order or environment make it work.
- You typed the same multi-step sequence a second time.
- `docs/agents/retro.md` or the docs describe it only as prose steps and you just followed them by hand.

Skip one command, a one-off, and anything the repo already has a command for.

## Make it

1. Look first: `ls scripts`, the task runner, `retro.md`. Fix or extend what exists.
2. One script per procedure in the repo's `scripts/`, named for the action (`run-app`, `debug-app`, `deploy-staging`). It takes the changing parts as arguments, checks what it needs first, fails loudly and prints what it did.
3. No secret values in it; get them the way the project already does. A script never widens permission: release, delete and publish still wait for the owner.
4. Run it from a clean shell. It must work, and fail when its input is wrong.
5. Point to it where the next session looks: a `retro.md` entry under the area (`run`, `deploy`), with the command.

Done when the script and its pointer are committed and the report names them.
