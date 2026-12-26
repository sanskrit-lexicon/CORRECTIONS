# coding=utf-8
# Download a prior day's cfr-YYYYMMDD.tsv, format it, and upload it as a GitHub issue.
# NOTE: Active correction intake lives in https://github.com/sanskrit-lexicon/csl-corrections
from datetime import datetime
import sys
import urllib.error
import urllib.parse
import urllib.request

import cfr_adj1
import upload_github_issue1

ALLOWED_HOST = "www.sanskrit-lexicon.uni-koeln.de"
URL_BASE = f"https://{ALLOWED_HOST}/scans/csl-corrections/app/correction_response"
HTTP_TIMEOUT_SECONDS = 30

COLOGNE_DICTS = (
    "acc", "ae", "ap", "ap90", "ben", "bhs", "bop", "bor", "bur", "cae", "ccs",
    "gra", "gst", "ieg", "inm", "krm", "lan", "lrv", "mci", "md", "mw", "mw72",
    "mwe", "pd", "pe", "pgn", "pui", "pw", "pwg", "sch", "shs", "skd", "stc",
    "vcp", "vei", "wil", "yat",
)


def read_lines(filein):
    with open(filein, encoding="utf-8", mode="r") as f:
        lines = [x.rstrip("\r\n") for x in f]
    print(len(lines), "read from", filein)
    return lines


def write_lines(fileout, outarr, print_flag=False):
    with open(fileout, "w", encoding="utf-8") as f:
        for out in outarr:
            f.write(out + "\n")
    if print_flag:
        print(len(outarr), "lines written to", fileout)


def check_ymd(date_str):
    try:
        datetime.strptime(date_str, "%Y%m%d")
        return True
    except ValueError:
        return False


def build_cfr_url(ymd):
    if not check_ymd(ymd):
        raise ValueError("Invalid date. Expect date in format yyyymmdd")
    url = f"{URL_BASE}/cfr-{ymd}.tsv"
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "https" or parsed.netloc != ALLOWED_HOST:
        raise ValueError(f"Disallowed URL: {url}")
    return url


def partition(lines):
    good = []
    bad = []
    for line in lines:
        parts = line.split("\t")
        if len(parts) < 2:
            bad.append("")
            continue
        d = parts[1]
        if d.lower().strip() in COLOGNE_DICTS:
            good.append(d)
        else:
            bad.append(d)
    return good, bad


def main(argv):
    if len(argv) != 2:
        print("Usage: python3 download_cfr_ymd.py <YYYYMMDD>", file=sys.stderr)
        return 2
    ymd = argv[1]
    cur_ymd = datetime.now().strftime("%Y%m%d")
    if not check_ymd(ymd):
        print("Invalid date. Expect date in format yyyymmdd", file=sys.stderr)
        return 1
    if ymd >= cur_ymd:
        print("Date should be <", cur_ymd, file=sys.stderr)
        return 1

    urlfile = f"cfr-{ymd}.tsv"
    url = build_cfr_url(ymd)
    print(f"Downloading {urlfile}")

    lines = []
    try:
        req = urllib.request.Request(url, method="GET")
        with urllib.request.urlopen(req, timeout=HTTP_TIMEOUT_SECONDS) as response:
            for raw in response:
                lines.append(raw.decode("utf-8").rstrip("\r\n"))
    except (urllib.error.URLError, OSError, UnicodeDecodeError) as exc:
        print(f"Error downloading {url}: {exc}", file=sys.stderr)
        return 1

    print(len(lines), "lines read from server", urlfile)
    write_lines(urlfile, lines, print_flag=True)

    fileout = f"cfr_{ymd}.txt"
    cfr_adj1.adjust(urlfile, fileout)
    upload_github_issue1.upload_cfr(fileout)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
