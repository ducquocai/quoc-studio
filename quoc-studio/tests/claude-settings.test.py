#!/usr/bin/env python3
"""Tests for claude-settings.py. Run: python3 claude-settings.test.py"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

SCRIPT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "claude-settings.py")
BOTH = {"subagentPromptCacheTtl": "1h", "env": {"CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS": "4"}}


class Settings(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = os.path.join(tmp.name, "cfg")
        os.mkdir(self.dir)
        self.path = os.path.join(self.dir, "settings.json")

    def run_script(self, *args, **env):
        base = {"PATH": os.environ["PATH"], "CLAUDE_CONFIG_DIR": self.dir, "CLAUDECODE": "1",
                "CLAUDE_CODE_SESSION_ATTENDED": "1"}
        base.update(env)
        return subprocess.run([sys.executable, SCRIPT, *args], env=base, capture_output=True, text=True)

    def put(self, data):
        with open(self.path, "w") as f:
            f.write(data if isinstance(data, str) else json.dumps(data))

    def read(self, path=None):
        with open(path or self.path) as f:
            return json.load(f)

    def test_asks_then_applies_and_stays_silent(self):
        out = self.run_script("check").stdout
        self.assertIn("subagentPromptCacheTtl", out)
        self.assertIn("CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS", out)
        self.assertEqual(self.run_script("apply").returncode, 0)
        self.assertEqual(self.read(), BOTH)
        self.assertEqual(self.run_script("check").stdout, "")

    def test_apply_keeps_other_keys_and_backs_up_once(self):
        before = {"model": "opus", "env": {"A": "1"}, "note": "ti\u1ebfng"}
        self.put(before)
        os.chmod(self.path, 0o600)
        self.run_script("apply")
        after = self.read()
        self.assertEqual(after["model"], "opus")
        self.assertEqual(after["note"], "ti\u1ebfng")
        self.assertEqual(after["env"], {"A": "1", "CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS": "4"})
        self.assertEqual(os.stat(self.path).st_mode & 0o777, 0o600)
        self.put({"model": "sonnet"})
        self.run_script("apply")
        self.assertEqual(self.read(self.path + ".quoc-bak"), before)

    def test_user_values_are_never_overwritten(self):
        self.put({"subagentPromptCacheTtl": "5m"})
        out = self.run_script("check").stdout
        self.assertNotIn("subagentPromptCacheTtl", out)
        self.assertIn("Turn on this setting", out)
        self.run_script("apply")
        self.assertEqual(self.read()["subagentPromptCacheTtl"], "5m")
        self.put({"env": {"CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS": "12", "FORCE_PROMPT_CACHING_5M": "1"}})
        os.remove(os.path.join(self.dir, "quoc-studio-settings-answered"))
        self.assertEqual(self.run_script("check").stdout, "")

    def test_shell_variables_count_as_set(self):
        out = self.run_script("check", ENABLE_PROMPT_CACHING_1H="1", CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS="9").stdout
        self.assertEqual(out, "")

    def test_decline_silences_check_but_not_setup(self):
        self.run_script("decline")
        self.assertEqual(self.run_script("check").stdout, "")
        self.assertIn("Turn on", self.run_script("check", "--again").stdout)
        self.assertFalse(os.path.exists(self.path))

    def test_silent_outside_an_interactive_claude_code_session(self):
        for env in ({"CLAUDECODE": ""}, {"CLAUDE_CODE_SESSION_ATTENDED": "0"}, {"CLAUDE_CODE_REMOTE": "true"}):
            self.assertEqual(self.run_script("check", **env).stdout, "", env)

    def test_symlink_is_not_written(self):
        target = os.path.join(self.dir, "real.json")
        with open(target, "w") as f:
            f.write("{}")
        os.symlink(target, self.path)
        self.assertIn("symlink", self.run_script("check").stdout)
        out = self.run_script("apply").stdout
        self.assertEqual(json.loads(out[out.index("{"):]), BOTH)
        self.assertEqual(self.read(target), {})
        self.assertTrue(os.path.islink(self.path))
        self.assertEqual(self.run_script("check").stdout, "")

    def test_broken_file_is_left_alone(self):
        for bad in ("{ nope", "[]", '{"env": 1}'):
            self.put(bad)
            self.assertEqual(self.run_script("check").stdout, "", bad)
            self.assertNotEqual(self.run_script("apply").returncode, 0, bad)
            with open(self.path) as f:
                self.assertEqual(f.read(), bad)


if __name__ == "__main__":
    unittest.main()
