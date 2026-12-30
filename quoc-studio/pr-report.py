#!/usr/bin/env python3
"""Gate timing report for merged PRs. Read-only: `gh api` reads, no writes.

Usage: pr-report.py OWNER/REPO [--since YYYY-MM-DD] [--until YYYY-MM-DD] [--summary]
       pr-report.py --from-json prs.json ...   (saved PR nodes instead of GitHub)
Default range: the last 28 days by merge date (UTC), both ends included.

Gate comments, read from the first lines of each PR comment or review:
  REVIEW <sha> <model>
  REAL TEST <sha> PASS|FAIL, PASS <sha>, FAIL <sha>, Real test verdict: PASS|FAIL,
  or REAL TEST <sha> <artifact> followed by one of those lines.
Only comments posted before the merge count.

Hours: review = open to first REVIEW. pass = open to last PASS.
wait = the later of the last REVIEW and last PASS, to the merge (PRs with both).
Size by added plus deleted lines: S up to 100, M up to 500, L above.

Escaped defect (heuristic): a later merged PR titled fix or revert, created after PR N
merged, that names #N in its title or `## Issue` section (whole body when it has none),
or says `Reverts ...#N`. Limits: a mention is not proof that N caused the defect; a fix
that does not name N, or lands without a PR, is missed; recent PRs have had less time
to be found broken.
"""
import argparse
import datetime as dt
import json
import re
import statistics
import subprocess
import sys

QUERY = """
query($q:String!,$endCursor:String){search(query:$q,type:ISSUE,first:25,after:$endCursor){
issueCount pageInfo{hasNextPage endCursor}
nodes{... on PullRequest{number title body createdAt mergedAt additions deletions
comments(first:100){totalCount nodes{body createdAt}}
reviews(first:100){totalCount nodes{body submittedAt}}}}}}
"""

SHA = r"`?[0-9a-f]{7,40}`?"
TEST = r"(?:re-?)?(?:real[ -]?)?test"
REVIEW_RE = re.compile(rf"REVIEW {SHA} \S+", re.I)
VERDICT_RES = [
    re.compile(rf"(PASS|FAIL) {SHA}\b"),
    re.compile(rf"{TEST} {SHA}(?: -)? (PASS|FAIL)\b", re.I),
    re.compile(rf"{TEST} (PASS|FAIL) {SHA}\b", re.I),
    re.compile(r"(?:real[ -]test )?verdict: \**(PASS|FAIL)\b", re.I),
]
TEST_HEADER_RE = re.compile(rf"{TEST} {SHA}", re.I)
SIZES = ("S", "M", "L")


def clean(line):
    return line.strip().lstrip("#>* ").replace("**", "")


def classify(body):
    """'review', 'pass', 'fail', 'unparsed' (looks like a gate comment) or None."""
    lines = [clean(x) for x in (body or "").splitlines() if x.strip()][:4]
    if not lines:
        return None
    first = lines[0]
    if REVIEW_RE.match(first):
        return "review"
    header = TEST_HEADER_RE.match(first)
    for line in lines if header else lines[:1]:
        for pattern in VERDICT_RES:
            found = pattern.match(line)
            if found:
                return found.group(1).lower()
    if header or re.match(rf"(REVIEW|PASS|FAIL) {SHA}|REVIEW\b.*{SHA}|real[ -]test\b", first, re.I):
        return "unparsed"
    return None


def when(text):
    return dt.datetime.fromisoformat(text.replace("Z", "+00:00"))


def hours(start, end):
    return None if start is None or end is None else (end - start).total_seconds() / 3600


def size_of(pr):
    lines = pr["additions"] + pr["deletions"]
    return "S" if lines <= 100 else "M" if lines <= 500 else "L"


def measure(pr):
    opened, merged = when(pr["createdAt"]), when(pr["mergedAt"])
    events = [(c["createdAt"], c["body"]) for c in pr["comments"]["nodes"]]
    events += [(r["submittedAt"], r["body"]) for r in pr.get("reviews", {}).get("nodes", []) if r.get("submittedAt")]
    seen = {"review": [], "pass": [], "fail": [], "unparsed": []}
    for at, body in events:
        kind = classify(body)
        if kind and when(at) <= merged:
            seen[kind].append(when(at))
    first_review = min(seen["review"], default=None)
    last_review = max(seen["review"], default=None)
    last_pass = max(seen["pass"], default=None)
    ready = max(last_review, last_pass) if last_review and last_pass else None
    truncated = any(pr.get(k, {}).get("totalCount", 0) > len(pr.get(k, {}).get("nodes", [])) for k in ("comments", "reviews"))
    return {
        "number": pr["number"],
        "week": (merged.date() - dt.timedelta(days=merged.weekday())).isoformat(),
        "size": size_of(pr),
        "review_h": hours(opened, first_review),
        "pass_h": hours(opened, last_pass),
        "wait_h": hours(ready, merged),
        "reviews": len(seen["review"]),
        "fails": len(seen["fail"]),
        "unparsed": len(seen["unparsed"]),
        "truncated": truncated,
        "escaped_by": [],
    }


def references(pr):
    """PR numbers that a fix or revert PR names as the thing it repairs."""
    title, body = pr["title"], pr.get("body") or ""
    revert = bool(re.match(r"revert\b", title, re.I))
    if not (revert or re.match(r"fix\b", title, re.I)):
        return set()
    issue = re.search(r"^## Issue\b(.*?)(?=^## |\Z)", body, re.M | re.S)
    text = title + "\n" + (issue.group(1) if issue and not revert else body)
    text += "\n" + "\n".join(re.findall(r"^Reverts \S*#\d+", body, re.M))
    # `other/repo#5` is another repository, so a letter before # excludes it.
    found = re.findall(r"(?<![\w/])#(\d+)\b|^Reverts \S*#(\d+)|/pull/(\d+)\b", text, re.M)
    return {int(n) for groups in found for n in groups if n}


def build_report(prs, since, until):
    """Rows for PRs merged in [since, until]; later PRs still count as fixes."""
    by_number = {p["number"]: p for p in prs}
    rows = {p["number"]: measure(p) for p in prs if since <= when(p["mergedAt"]).date() <= until}
    for fix in prs:
        for n in references(fix):
            if n in rows and n != fix["number"] and when(by_number[n]["mergedAt"]) <= when(fix["createdAt"]):
                rows[n]["escaped_by"].append(fix["number"])
    for row in rows.values():
        row["escaped_by"].sort()
    return [rows[n] for n in sorted(rows)]


def median(rows, key):
    values = [r[key] for r in rows if r[key] is not None]
    return statistics.median(values) if values else None


def show(value):
    return "-" if value is None else f"{value:.2f}" if isinstance(value, float) else str(value)


def table(header, body):
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    return "\n".join(lines + ["| " + " | ".join(show(c) for c in row) + " |" for row in body])


def weekly_row(week, size, rows):
    return [week, size, len(rows), median(rows, "review_h"), median(rows, "pass_h"), median(rows, "wait_h"),
            None if median(rows, "reviews") is None else f"{median(rows, 'reviews'):g}", sum(r["fails"] for r in rows), sum(bool(r["escaped_by"]) for r in rows)]


def render(rows, since, until, summary=False):
    out = [f"## Merged {since} to {until}: {len(rows)} PRs", "",
           "Medians in hours; `-` means no data. FAIL is a total, escaped is the number of PRs.", ""]
    body = []
    for week in sorted({r["week"] for r in rows}) + ["all"]:
        in_week = [r for r in rows if week in ("all", r["week"])]
        for size in SIZES + ("all",):
            group = [r for r in in_week if size in ("all", r["size"])]
            if group:
                body.append(weekly_row(week, size, group))
    out += [table(["week of", "size", "PRs", "review h", "pass h", "wait h", "REVIEWs", "FAILs", "escaped"], body), "",
            "Size: S up to 100 changed lines, M up to 500, L above.", "",
            "## Coverage", "",
            table(["could not be parsed", "PRs"], [
                ["no REVIEW and no PASS/FAIL", sum(not r["reviews"] and r["pass_h"] is None and not r["fails"] for r in rows)],
                ["no REVIEW", sum(not r["reviews"] for r in rows)],
                ["no PASS", sum(r["pass_h"] is None for r in rows)],
                ["has a gate-like comment with no verdict read", sum(bool(r["unparsed"]) for r in rows)],
                ["over 100 comments or reviews, truncated", sum(r["truncated"] for r in rows)],
            ]), "",
            "Escaped defects are a heuristic: a later fix or revert PR names the PR. See `--help` for its limits."]
    if not summary:
        out += ["", "## Per PR", "",
                table(["PR", "week of", "size", "review h", "pass h", "wait h", "REVIEWs", "FAILs", "fixed by"],
                      [[f"#{r['number']}", r["week"], r["size"], r["review_h"], r["pass_h"], r["wait_h"], r["reviews"],
                        r["fails"], " ".join(f"#{n}" for n in r["escaped_by"]) or "-"] for r in rows])]
    return "\n".join(out)


def gh(args):
    done = subprocess.run(["gh", "api", *args], capture_output=True, text=True)
    if done.returncode:
        sys.exit(done.stderr.strip() or "gh failed")
    return done.stdout


def fetch(repo, since):
    """Every PR merged since `since`, so fixes merged after the range are seen."""
    gh([f"repos/{repo}", "--silent"])  # search answers 0 PRs for a repo that does not exist
    out = gh(["graphql", "--paginate", "-f", f"query={QUERY}", "-f", f"q=repo:{repo} is:pr is:merged merged:>={since}"])
    decoder, text, at, prs, total = json.JSONDecoder(), out.strip(), 0, [], 0
    while at < len(text):
        page, at = decoder.raw_decode(text, at)
        at += len(text[at:]) - len(text[at:].lstrip())
        total = page["data"]["search"]["issueCount"]
        prs += page["data"]["search"]["nodes"]
    if total > len(prs):
        sys.exit(f"GitHub search returned {len(prs)} of {total} PRs (its limit is 1000). Use a later --since.")
    return prs


def main(argv=None):
    today = dt.datetime.now(dt.timezone.utc).date()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("repo", nargs="?", help="OWNER/REPO")
    ap.add_argument("--since", type=dt.date.fromisoformat)
    ap.add_argument("--until", type=dt.date.fromisoformat, default=today)
    ap.add_argument("--summary", action="store_true", help="leave out the per-PR table")
    ap.add_argument("--from-json", help="read a JSON list of PR nodes instead of GitHub")
    args = ap.parse_args(argv)
    since = args.since or args.until - dt.timedelta(days=27)
    if bool(args.repo) == bool(args.from_json):
        ap.error("give OWNER/REPO or --from-json")
    if args.from_json:
        with open(args.from_json, encoding="utf-8") as f:
            prs = json.load(f)
    else:
        prs = fetch(args.repo, since)
    print(render(build_report(prs, since, args.until), since, args.until, args.summary))


if __name__ == "__main__":
    main()
