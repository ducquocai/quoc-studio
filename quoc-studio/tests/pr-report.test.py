#!/usr/bin/env python3
"""Tests for ../pr-report.py on fixed sample data. Run: python3 quoc-studio/tests/pr-report.test.py"""
import contextlib
import datetime as dt
import importlib.util
import io
import json
import os
import tempfile
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = importlib.util.spec_from_file_location("pr_report", os.path.join(HERE, "..", "pr-report.py"))
report = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(report)

A, B = "a" * 40, "b1234567"


def at(day, hour=0):
    return f"2026-03-{day:02d}T{hour:02d}:00:00Z"


def pr(number, title="feat: x", created=at(2), merged=at(3), lines=10, comments=(), body=""):
    return {"number": number, "title": title, "body": body, "createdAt": created, "mergedAt": merged,
            "additions": lines, "deletions": 0,
            "comments": {"totalCount": len(comments), "nodes": [{"createdAt": c[0], "body": c[1]} for c in comments]},
            "reviews": {"totalCount": 0, "nodes": []}}


SAMPLE = [
    pr(1, comments=[
        (at(2, 1), f"REVIEW {A} model-x\n\ntext"),
        (at(2, 2), f"FAIL {A}\nwhy"),
        (at(2, 3), f"REVIEW {B} model-x"),
        (at(2, 5), f"REAL TEST {B} PASS"),
        (at(3, 1), f"FAIL {B}"),  # after the merge: not counted
    ]),
    pr(2, lines=200, created=at(4), merged=at(5), comments=[(at(4, 6), "Looks good to me")]),
    pr(3, "fix(a): repair it", created=at(6), merged=at(7), lines=900,
       body="## Issue\nSince #1 the list is empty.\n## Scope\nNot #2."),
    pr(4, 'Revert "feat: x"', created=at(10), merged=at(11), body="Reverts example/repo#2"),
    pr(5, "fix: opened before #4 merged", created=at(9), merged=at(12), body="## Issue\nSee #4 and other/repo#1."),
]


def build(prs=SAMPLE, since=1, until=31):
    return report.build_report(prs, dt.date(2026, 3, since), dt.date(2026, 3, until))


class Classify(unittest.TestCase):
    def test_gate_comment_forms(self):
        cases = {
            f"REVIEW {A} opus": "review",
            f"PASS {B}": "pass",
            f"FAIL {B} (grader)": "fail",
            f"REAL TEST {B} PASS": "pass",
            f"REAL-TEST {A} FAIL": "fail",
            f"REAL TEST PASS {A}": "pass",
            f"REAL TEST {A} windows-build\n\nPASS {A}\n\ndetails": "pass",
            f"REAL TEST {A} build-1\n\nVerdict: FAIL. Missing proof.": "fail",
            f"Real test verdict: PASS\n\nHead: `{A}`": "pass",
            f"REAL TEST {A} rendered docs\n\nFAIL {A}": "fail",
            f"REAL-TEST {A} UNMEASURED": "unparsed",
            f"Real test on {B}: not passed yet.": "unparsed",
            "Owner notes\n\nPASS was reported by hand": None,
            f"Merge notes: `REVIEW {A} opus` has no blockers": None,
            "": None,
        }
        for body, want in cases.items():
            self.assertEqual(report.classify(body), want, body)


class Metrics(unittest.TestCase):
    def test_one_pr(self):
        row = build()[0]
        self.assertEqual((row["review_h"], row["pass_h"], row["wait_h"]), (1.0, 5.0, 19.0))
        self.assertEqual((row["reviews"], row["fails"], row["size"], row["week"]), (2, 1, "S", "2026-03-02"))

    def test_no_gate_comments(self):
        row = build()[1]
        self.assertEqual((row["review_h"], row["pass_h"], row["wait_h"], row["reviews"]), (None, None, None, 0))
        self.assertEqual(row["size"], "M")

    def test_size_limits(self):
        sizes = [report.size_of({"additions": n, "deletions": 0}) for n in (100, 101, 500, 501)]
        self.assertEqual(sizes, ["S", "M", "M", "L"])

    def test_escaped_defects(self):
        # 3 names 1 in its Issue (2 only under Scope); 4 reverts 2; 5 was opened before 4 merged.
        self.assertEqual({r["number"]: r["escaped_by"] for r in build()}, {1: [3], 2: [4], 3: [], 4: [], 5: []})

    def test_fix_after_the_range_still_counts(self):
        rows = build(until=4)
        self.assertEqual([(r["number"], r["escaped_by"]) for r in rows], [(1, [3])])

    def test_render(self):
        text = report.render(build(), dt.date(2026, 3, 1), dt.date(2026, 3, 31))
        self.assertIn("| all | all | 5 | 1.00 | 5.00 | 19.00 | 0 | 1 | 2 |", text)
        self.assertIn("| no REVIEW and no PASS/FAIL | 4 |", text)
        self.assertIn("| #1 | 2026-03-02 | S | 1.00 | 5.00 | 19.00 | 2 | 1 | #3 |", text)
        self.assertNotIn("## Per PR", report.render(build(), dt.date(2026, 3, 1), dt.date(2026, 3, 31), summary=True))


class Cli(unittest.TestCase):
    def test_from_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "prs.json")
            with open(path, "w", encoding="utf-8") as f:
                json.dump(SAMPLE, f)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                report.main(["--from-json", path, "--until", "2026-03-28", "--summary"])
        self.assertIn("Merged 2026-03-01 to 2026-03-28: 5 PRs", out.getvalue())

    def test_fetch_reads_every_page_and_refuses_a_cut_list(self):
        def pages(total, *nodes):
            return "\n".join(json.dumps({"data": {"search": {"issueCount": total, "nodes": n}}}) for n in nodes)

        def gh(stdout):
            return mock.patch.object(report.subprocess, "run",
                                     return_value=mock.Mock(returncode=0, stdout=stdout, stderr=""))

        with gh(pages(2, [SAMPLE[0]], [SAMPLE[1]])) as run:
            self.assertEqual([p["number"] for p in report.fetch("example/repo", dt.date(2026, 3, 1))], [1, 2])
            self.assertEqual([c[0][0][:3] for c in run.call_args_list],
                             [["gh", "api", "repos/example/repo"], ["gh", "api", "graphql"]])
            self.assertNotIn("mutation", report.QUERY)
        with gh(pages(1001, [SAMPLE[0]])), self.assertRaises(SystemExit):
            report.fetch("example/repo", dt.date(2026, 3, 1))

    def test_fetch_stops_on_a_repo_that_does_not_exist(self):
        missing = mock.Mock(returncode=1, stdout="", stderr="gh: Not Found (HTTP 404)")
        with mock.patch.object(report.subprocess, "run", return_value=missing), self.assertRaises(SystemExit) as stop:
            report.fetch("example/typo", dt.date(2026, 3, 1))
        self.assertIn("Not Found", str(stop.exception))


if __name__ == "__main__":
    unittest.main()
