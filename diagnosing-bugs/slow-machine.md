# Slow or hung machine

Check memory and swap by process before suspecting the code (macOS, read-only):

```bash
sysctl vm.swapusage
/usr/bin/top -l 1 -n 10 -o mem -stats pid,ppid,mem,command
```

Call `/usr/bin/top` by path, since another `top` may come first on `PATH`; `ps -o rss` can fail.

- **Orphan simulator `logd`**: large MEM, and `ps -p <pid> -o ppid=,command=` shows parent pid 1 and a `CoreSimulator` path (macOS runs its own `/usr/libexec/logd`, not an orphan). One grew to tens of GB, mostly swap (cause unknown). `lsof -p <pid> | grep -om1 'CoreSimulator/Devices/[0-9A-F-]*'` names its device; `pgrep -fl 'launchd_sim.*<UUID>'` printing nothing confirms the orphan. No device from `lsof` means not confirmed. A small one is harmless.
- **A process you did not start** (an orphan `logd`, or another session's): end it only with the owner's approval. `SIGTERM` may not end it, and after `SIGKILL` the exit can take over a minute.
- **Your own simulator**: after the test run, `xcrun simctl shutdown <UUID>`.

Done when the report names the process holding the memory with its MEM, or says memory and swap are not the cause.
