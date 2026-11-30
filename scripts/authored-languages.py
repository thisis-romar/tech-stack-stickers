#!/usr/bin/env python3
"""Measure the nonblank source lines a GitHub account last authored."""
import argparse
import collections
import json
import os
import pathlib
import re
import subprocess
import tempfile
import urllib.parse
import urllib.request


def github_pages(path, **query):
    query.update(per_page=100)
    url = f"https://api.github.com/{path}?{urllib.parse.urlencode(query)}"
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "authored-languages"}
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    while url:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as response:
            yield from json.load(response)
            links = response.headers.get("Link", "")
            match = re.search(r'<([^>]+)>; rel="next"', links)
            url = match.group(1) if match else None


def command(*args, cwd=None):
    return subprocess.check_output(args, cwd=cwd)


def attributed_lines(checkout, revision, paths, commits):
    count = 0
    for path in paths:
        blame = command("git", "blame", "--line-porcelain", revision, "--", path, cwd=checkout)
        commit = None
        for line in blame.split(b"\n"):
            if line.startswith(b"\t"):
                if commit in commits and line[1:].strip():
                    count += 1
                commit = None
            elif commit is None and re.fullmatch(rb"[0-9a-f]{40} \d+ \d+( \d+)?", line):
                commit = line.split(b" ", 1)[0]
    return count


def scan(repository, user, checkout):
    name = repository["full_name"]
    branch = repository["default_branch"]
    refs = command("git", "ls-remote", repository["clone_url"], f"refs/heads/{branch}")
    if not refs:
        if repository["size"] == 0:
            return None, {}
        raise RuntimeError(f"Default branch missing for {name}")
    command("git", "clone", "--quiet", "--no-tags", "--single-branch", "--no-checkout",
            "--branch", branch, repository["clone_url"], str(checkout))
    revision = command("git", "rev-parse", "HEAD", cwd=checkout).decode().strip()
    languages = json.loads(command("github-linguist", str(checkout), "--rev", revision,
                                   "--breakdown", "--json"))
    commits = {
        commit["sha"].encode()
        for commit in github_pages(f"repos/{name}/commits", author=user, sha=revision)
        if (commit.get("author") or {}).get("login", "").casefold() == user.casefold()
    } if languages else set()
    counts = {
        lang: count
        for lang, entry in languages.items()
        if (count := attributed_lines(checkout, revision, entry["files"], commits))
    } if commits else {}
    return revision, counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("username")
    parser.add_argument("--output", type=pathlib.Path, default=pathlib.Path("authored-languages.json"))
    args = parser.parse_args()

    user = urllib.parse.quote(args.username, safe="")
    repositories = list(github_pages(f"users/{user}/repos", type="owner", sort="full_name"))
    totals = collections.Counter()
    details = []
    for repo in repositories:
        if repo["private"] or repo["owner"]["login"].casefold() != args.username.casefold():
            continue
        with tempfile.TemporaryDirectory(prefix="authored-languages-") as tmp:
            revision, counts = scan(repo, args.username, pathlib.Path(tmp) / "repo")
        totals.update(counts)
        details.append({"repository": repo["full_name"], "revision": revision, "lines": counts})
        print(f'{repo["full_name"]}: {sum(counts.values()):,} attributed lines', flush=True)

    total = totals.total()
    results = {
        "username": args.username,
        "metric": "nonblank lines on public default branches attributed by Git blame",
        "total_lines": total,
        "languages": [
            {"language": name, "lines": count, "percent": round(100 * count / total, 4)}
            for name, count in sorted(totals.items(), key=lambda pair: (-pair[1], pair[0]))
        ],
        "repositories": details,
    }
    args.output.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    for row in results["languages"]:
        print(f'{row["language"]:16} {row["lines"]:>10,} {row["percent"]:>8.4f}%')


if __name__ == "__main__":
    main()
