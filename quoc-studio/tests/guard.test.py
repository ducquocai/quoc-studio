#!/usr/bin/env python3
"""Tests for hooks/guard.py and the USD totals of token-report.py. Run: python3 guard.test.py"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def write(path, records):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.writelines(json.dumps(r) + "\n" for r in records)


def assistant(stop="end_turn", tokens=1000, content=(), cwd="", mid=None, model="claude-opus-5-6", usage=None):
    u = usage or {"cache_read_input_tokens": tokens}
    m = {"stop_reason": stop, "usage": u, "content": list(content), "model": model, "id": mid}
    return {"type": "assistant", "cwd": cwd, "message": m}


RESUME = {"type": "user", "origin": {"kind": "coordinator"}, "message": {"content": "go on"}}


def run(data, env=None):
    r = subprocess.run([sys.executable, os.path.join(ROOT, "hooks/guard.py")], input=json.dumps(data),
                       capture_output=True, text=True, env=dict(os.environ, **(env or {})), check=True)
    return json.loads(r.stdout) if r.stdout else None


class Guard(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.log = os.path.join(self.tmp.name, "s.jsonl")
        write(self.log, [{"type": "user", "message": {"content": "use quoc-studio"}}])

    def agent(self, **args):
        return run({"tool_name": "Agent", "transcript_path": self.log, "tool_input": args})

    def test_agent_model_row(self):
        self.assertIsNotNone(self.agent(prompt="x"))
        self.assertIsNotNone(self.agent(model="opus", prompt="rebase and fix PR text"))
        self.assertIsNotNone(self.agent(subagent_type="fork", prompt="x"))
        self.assertIsNone(self.agent(model="opus", prompt="brief\nTop row: risky review"))
        self.assertIsNone(self.agent(model="sonnet", prompt="x"))

    def test_other_sessions_are_left_alone(self):
        write(self.log, [])
        self.assertIsNone(self.agent(prompt="x"))

    def send(self, records, description="work"):
        sub = self.log[:-6] + "/subagents/agent-a1"
        write(sub + ".jsonl", records)
        with open(sub + ".meta.json", "w") as f:
            json.dump({"description": description}, f)
        return run({"tool_name": "SendMessage", "transcript_path": self.log, "tool_input": {"to": "a1"}})

    def test_resume_limit(self):
        twice = [assistant(), RESUME, assistant(), RESUME, assistant()]
        self.assertIsNone(self.send([assistant(), RESUME, assistant()]))
        self.assertIsNotNone(self.send(twice))
        self.assertIsNone(self.send(twice, "deep-question advisor"))
        self.assertIsNotNone(self.send([assistant(tokens=250_000)]))
        # A running agent takes a course correction at any size.
        self.assertIsNone(self.send([assistant("tool_use", 250_000)]))

    def test_merge_without_pull_blocks_stop(self):
        def g(*args, cwd=self.tmp.name):
            subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args], cwd=cwd, check=True, capture_output=True)

        remote, local, other = (os.path.join(self.tmp.name, n) for n in ("remote.git", "local", "other"))
        g("init", "-q", "--bare", "-b", "trunk", remote)
        for clone in (other, local):
            g("clone", "-q", remote, clone)
            if clone == other:
                g("commit", "-q", "--allow-empty", "-m", "1", cwd=other)
                g("push", "-q", "origin", "HEAD:trunk", cwd=other)
        # The origin URL names a GitHub repo and git rewrites it to the local bare one.
        g("remote", "set-url", "origin", "https://github.com/o/r.git", cwd=local)
        g("config", f"url.{remote}.insteadOf", "https://github.com/o/r.git", cwd=local)
        cmd = {"type": "tool_use", "name": "Bash", "input": {"command": f"cd {local} && gh pr merge 1 -R o/r"}}
        write(self.log, [assistant(content=[cmd], cwd=self.tmp.name)])
        data = {"hook_event_name": "Stop", "transcript_path": self.log}
        self.assertIsNone(run(data))
        g("commit", "-q", "--allow-empty", "-m", "2", cwd=other)
        g("push", "-q", "origin", "HEAD:trunk", cwd=other)
        self.assertIn(local, run(data)["reason"])
        self.assertIsNone(run(dict(data, stop_hook_active=True)))
        g("pull", "-q", "--ff-only", cwd=local)
        self.assertIsNone(run(data))


class Usd(unittest.TestCase):
    def test_usd_by_cause_and_dedup(self):
        with tempfile.TemporaryDirectory() as d:
            log = os.path.join(d, "s.jsonl")
            u = {"input_tokens": 1_000_000, "cache_read_input_tokens": 1_000_000, "output_tokens": 1_000_000,
                 "cache_creation_input_tokens": 2_000_000,
                 "cache_creation": {"ephemeral_5m_input_tokens": 1_000_000, "ephemeral_1h_input_tokens": 1_000_000}}
            write(log, [assistant(mid="1", usage=u), assistant(mid="1", usage=u),
                        assistant(mid="2", model="mystery", usage={"output_tokens": 5})])
            out = subprocess.run([sys.executable, os.path.join(ROOT, "quoc-studio/token-report.py"), log],
                                 capture_output=True, text=True, check=True).stdout
        self.assertIn("| claude-opus-5-6 | 13.00 | 0.20 | 4.00 | 20.00 | 37.20 |", out)
        self.assertIn("Not priced, left out of USD: mystery", out)


if __name__ == "__main__":
    unittest.main()
