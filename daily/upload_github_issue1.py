"""python3 upload_github_issue1.py <cfr_YYYYMMDD.txt>  (ejf 21 April 2025)
Adapted from app/correction_response/upload_github_issue.py (Dr. Dhaval Patel, 2019).

Dec 26, 2026: Switch from deprecated Basic Auth to Bearer token header,
require CLI filename argument instead of hardcoded date, add HTTP timeout.
"""
import os
import sys

import requests

API_ISSUES_URL = "https://api.github.com/repos/sanskrit-lexicon/csl-orig/issues"
HTTP_TIMEOUT_SECONDS = 30


def read_lines(filein):
    with open(filein, encoding="utf-8", mode="r") as f:
        lines = [x.rstrip("\r\n") for x in f]
    print(len(lines), "read from", filein)
    return lines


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


def upload_cfr(filein):
    with open(filein, encoding="utf-8", mode="r") as f:
        bodytxt = f.read()
    entry = {"body": f"```\n{bodytxt}\n```", "title": os.path.basename(filein)}
    return create_issue(entry)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 upload_github_issue1.py <cfr_YYYYMMDD.txt>", file=sys.stderr)
        sys.exit(2)
    status = upload_cfr(sys.argv[1])
    sys.exit(0 if status == requests.codes.created else 1)
