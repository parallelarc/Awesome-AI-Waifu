"""Update or validate the bilingual Awesome AI Waifu lists."""

import argparse
import json
import os
import re
import sys
from datetime import date
from http.client import HTTPException
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
FILES = ("README.md", "README.zh-CN.md")
REPO = re.compile(r"https://github\.com/([\w.-]+/[\w.-]+)/?", re.I | re.ASCII)
ENTRY = re.compile(
    r"(?P<link>- \[(?P<name>[^\]]+)\]\((?P<url>https?://[^\s()]+)\))"
    r"(?: ⭐ ~[0-9]+(?:\.[0-9]k|k)?)? - (?P<description>\S.*)"
)
DATE = re.compile(r"^(> 📅 \*\*(?:Last Updated|最后更新时间)\*\*: )\d{4}-\d{2}-\d{2}", re.M)


def format_stars(count: int) -> str:
    if count < 1000:
        return f"~{count}"
    if count >= 100_000:
        return f"~{(count + 500) // 1000}k"
    whole, tenth = divmod((count + 50) // 100, 10)
    return f"~{whole}.{tenth}k" if tenth else f"~{whole}k"


def update_line(line, metadata, chinese=False):
    match = ENTRY.fullmatch(line)
    if not match:
        return line
    description = match["description"].rstrip()
    if metadata["archived"]:
        marker = "（已归档）" if chinese else "(archived)"
        if not description.endswith(marker):
            description += ("" if chinese else " ") + marker
    return f'{match["link"]} ⭐ {format_stars(metadata["stargazers_count"])} - {description}'


def valid_url(url):
    try:
        parts = urlsplit(url)
        if not parts.hostname or parts.username is not None:
            return False
        return parts.hostname != "github.com" or bool(REPO.fullmatch(url))
    except ValueError:
        return False


def parse_entries(filename, content):
    entries, errors = {}, []
    in_list = False
    in_fence = False
    for number, line in enumerate(content.splitlines(), 1):
        stripped = line.strip()
        if stripped.startswith(("```", "~~~")):
            in_fence = not in_fence
            in_list = False
            continue
        if in_fence:
            continue
        if not stripped or line.startswith("## ") or re.fullmatch(r"(?:-{3,}|\*{3,}|_{3,})", stripped):
            in_list = False
            continue
        if re.fullmatch(r"- \[[^\]]+\]\(#[^)]*\)", line):
            continue
        if line.startswith((">", "|", "<", "#")):
            continue
        if not (in_list or line.lstrip().startswith(("-", "*", "+")) or "](http" in line):
            continue
        match = ENTRY.fullmatch(line)
        where = f"{filename}:{number}"
        if not match or not match["name"].strip():
            errors.append(f"{where}: invalid entry: {line}")
            continue
        in_list = True
        url = match["url"]
        repo = REPO.fullmatch(url)
        if not valid_url(url):
            errors.append(f"{where}: invalid URL: {url}")
            continue
        key = url.rstrip("/").lower() if repo else url
        if key in entries:
            errors.append(f"{where}: duplicate URL: {url}")
        entries[key] = number
    return entries, errors


def fetch(url, retries=2):
    repo = REPO.fullmatch(url)
    target = f"https://api.github.com/repos/{repo[1]}" if repo else url
    request = Request(target, headers={"User-Agent": "Awesome-AI-Waifu"})
    token = os.getenv("GITHUB_TOKEN")
    if repo and token:
        request.add_unredirected_header("Authorization", f"Bearer {token}")
    for attempt in range(retries + 1):
        try:
            with urlopen(request, timeout=15) as response:
                if repo:
                    data = json.load(response)
                    if (not isinstance(data, dict)
                            or type(data.get("stargazers_count")) is not int
                            or not isinstance(data.get("archived"), bool)):
                        raise ValueError("invalid GitHub repository response")
                    return data
                return None
        except HTTPError as exc:
            if exc.code < 500 or attempt == retries:
                raise
        except (OSError, HTTPException):
            if attempt == retries:
                raise


def run(args):
    originals = {name: (ROOT / name).read_text(encoding="utf-8") for name in FILES}
    entries, errors = {}, []
    for name, content in originals.items():
        entries[name], issues = parse_entries(name, content)
        errors.extend(issues)

    repos = {name: {url for url in urls if REPO.fullmatch(url)}
             for name, urls in entries.items()}
    all_repos = set.union(*repos.values())
    all_urls = set.union(*(set(urls) for urls in entries.values()))
    if args.validate_pr:
        for name in FILES:
            for url in sorted(all_urls - set(entries[name])):
                errors.append(f"{name}: missing {url}")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1

    metadata = {}
    failed = False
    targets = all_repos if args.update else set()
    if args.check_links:
        targets = all_urls
    for url in sorted(targets):
        try:
            metadata[url] = fetch(url)
        except (OSError, HTTPException, ValueError) as exc:
            print(f"Unreachable: {url}: {exc}", file=sys.stderr)
            failed = True

    if args.validate_pr:
        if not failed:
            print(f"Validated both READMEs ({len(all_urls)} entries, {len(all_repos)} GitHub repositories).")
        return int(failed)
    if failed and args.strict:
        return 1

    updated = {}
    for name, content in originals.items():
        lines = content.split("\n")
        for url, number in entries[name].items():
            if metadata.get(url):
                lines[number - 1] = update_line(lines[number - 1], metadata[url], name == FILES[1])
        updated[name] = "\n".join(lines)
    if updated == originals:
        print("No changes.")
        return 0

    for name, content in updated.items():
        updated[name], count = DATE.subn(lambda m: m[1] + args.date.isoformat(), content)
        if count != 1:
            print(f"{name}: expected one update date", file=sys.stderr)
            return 1
    for name, content in updated.items():
        if content != originals[name]:
            if args.dry_run:
                print(f"Would update {name}")
            else:
                (ROOT / name).write_text(content, encoding="utf-8")
                print(f"Updated {name}")
    return 0


def parse_date(value):
    result = date.fromisoformat(value)
    if result.isoformat() != value:
        raise ValueError("expected YYYY-MM-DD")
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--update", action="store_true", help="sync stars and archive markers")
    mode.add_argument("--validate-pr", action="store_true", help="validate entries and parity")
    parser.add_argument("--check-links", action="store_true", help="check links during validation")
    parser.add_argument("--date", type=parse_date, metavar="YYYY-MM-DD")
    parser.add_argument("--strict", action="store_true", help="abort update on unreachable links")
    parser.add_argument("--dry-run", action="store_true", help="preview without writing")
    args = parser.parse_args(argv)
    if args.update and args.check_links:
        parser.error("--check-links requires --validate-pr")
    if args.validate_pr and (args.date or args.strict or args.dry_run):
        parser.error("--date, --strict and --dry-run require --update")
    args.date = args.date or date.today()
    return run(args)


if __name__ == "__main__":
    sys.exit(main())
