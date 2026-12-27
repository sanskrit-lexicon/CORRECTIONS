"""python3 upload_github_issue1.py <cfr_YYYYMMDD.txt>  (ejf 21 April 2025)
Adapted from app/correction_response/upload_github_issue.py (Dr. Dhaval Patel, 2019).

Dec 26, 2026: Switch from deprecated Basic Auth to Bearer token header,
require CLI filename argument instead of hardcoded date, add HTTP timeout.
"""
import os
import sys

import requests

API_ISSUES_URL = "https://api.github.com/repos/sanskrit-lexicon/csl-orig/issues"
API_SEARCH_ISSUES_URL = "https://api.github.com/search/issues"
REPO_SLUG = "sanskrit-lexicon/csl-orig"
HTTP_TIMEOUT_SECONDS = 30


def _is_header_row(entry):
    if len(entry) < 2:
        return False
    col0 = entry[0].strip().lower()
    col1 = entry[1].strip().lower()
    return col0 in ("", "timestamp", "date") and (
        "dict" in col1 or col0 in ("timestamp", "date")
    )


def read_pending_entries(tsvfile, lastcfrline):
    with open(lastcfrline, "r", encoding="utf-8") as f:
        lst = int(f.read().strip())
    print("lst=", lst)
    counter = 0
    result = []
    pending_lines = []
    with open(tsvfile, mode="r", encoding="utf-8") as f:
        for iline, line in enumerate(f):
            entry = line.rstrip("\r\n").split("\t")
            if len(entry) < 8:
                raise ValueError(f"Line {iline + 1} has {len(entry)} fields (expected 8)")
            if iline == 0 and _is_header_row(entry):
                continue
            if counter < lst:
                pass
            elif ":" not in entry[-1]:
                date = entry[0]
                dictionary = entry[1].lower()
                lnum = entry[2].strip()
                headword = entry[3]
                old = entry[4]
                new = entry[5]
                comment = entry[6]
                bodytxt = (
                    f"date:\t{date}\n"
                    f"dict:\t{dictionary}\n"
                    f"Lnum:\t{lnum}\n"
                    f"hw:\t{headword}\n"
                    f"old:\t{old}\n"
                    f"new:\t{new}\n"
                    f"comm:\t{comment}"
                )
                title = f"{dictionary}:{lnum}"
                result.append({"body": bodytxt, "title": title, "date": date})
                pending_lines.append((counter, line))
            counter += 1
    return pending_lines, result


def create_issue(entry):
    token = os.environ.get("GITHUB_ACCESS_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not token:
        raise RuntimeError("Set GITHUB_ACCESS_TOKEN (or GITHUB_TOKEN) before uploading issues.")
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
    }
    response = requests.post(
        API_ISSUES_URL,
        headers=headers,
        json=entry,
        timeout=HTTP_TIMEOUT_SECONDS,
    )
    print("status code =", response.status_code)
    if response.status_code == requests.codes.created:
        print(f"uploaded issue {entry['title']} to {API_ISSUES_URL}")
    else:
        print(
            f"problem uploading issue {entry['title']} to {API_ISSUES_URL}",
            file=sys.stderr,
        )
    return response.status_code


def issue_exists(title, token=None):
    """Return True if an issue with the exact title already exists in csl-orig."""
    token = token or os.environ.get("GITHUB_ACCESS_TOKEN") or os.environ.get("GITHUB_TOKEN")
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    query = f'repo:{REPO_SLUG} is:issue in:title "{title}"'
    response = requests.get(
        API_SEARCH_ISSUES_URL,
        headers=headers,
        params={"q": query, "per_page": 20},
        timeout=HTTP_TIMEOUT_SECONDS,
    )
    response.raise_for_status()
    items = response.json().get("items", [])
    return any(item.get("title") == title for item in items)


def upload_cfr(filein, skip_if_exists=True):
    title = os.path.basename(filein)
    if skip_if_exists and issue_exists(title):
        print(f"skipping upload: issue '{title}' already exists in {REPO_SLUG}")
        return requests.codes.ok
    with open(filein, encoding="utf-8", mode="r") as f:
        bodytxt = f.read()
    entry = {"body": f"```\n{bodytxt}\n```", "title": title}
    return create_issue(entry)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--allow-duplicate"]
    allow_dup = "--allow-duplicate" in sys.argv[1:]
    if len(args) != 1:
        print(
            "Usage: python3 upload_github_issue1.py [--allow-duplicate] <cfr_YYYYMMDD.txt>",
            file=sys.stderr,
        )
        sys.exit(2)
    status = upload_cfr(args[0], skip_if_exists=not allow_dup)
    sys.exit(0 if status in (requests.codes.created, requests.codes.ok) else 1)
