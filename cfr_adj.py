"""cfr_adj.py  Sep 29, 2014 (Python 3 port: Dec 26, 2026)
 Oct 17, 2014: Separate collations by dictionary
funderburkjim@gmail.com Oct 18, 2014: Use 'dictionaries' subdirectory.
      Put correction forms in dictionaries/X/ directory
 Usage: python3 cfr_adj.py cfr.tsv correctionform.txt
  Note: cfr.tsv is created from Google Spreadsheet
        'Sanskrit-Lexicon Correction form (Responses)'
        by 'File/Download as tab-separated values'
 Jul 18, 2015  Sort records by time, since Google doesn't append
   new records from Correction form to the end.
 Aug 2, 2015  Correct construction of sorttime.
 Dec 26, 2026  Port to Python 3; fix `eparts >= 2` -> `len(eparts) >= 2`;
   add PGN to knowndicts; replace bare except/exit and octal literal.
"""
import datetime
import os
import re
import sys


KNOWN_DICTS = (
    "AE", "AP", "AP90", "BEN", "BHS", "BOR", "BUR", "CAE", "CCS",
    "GRA", "MW", "MW72", "PUI", "PW", "PWG",
    "SCH", "SHS", "SKD", "STC", "VCP", "VEI", "WIL", "GST", "PD", "MD",
    "MCI", "YAT", "MWE", "INM", "IEG", "PE", "ACC", "BOP", "KRM", "PGN",
)


def oneline(x):
    parts = re.split(r"[\r\n]", x)
    return " ".join(parts)


class CFR:
    def __init__(self, line, n):
        parts = line.split("\t")
        self.line = line
        self.n = n
        if len(parts) != 8:
            raise ValueError(f"Expected 8 tab-separated fields on line {n}, got {len(parts)}")
        self.time = oneline(parts[0])
        # Jul 18, 2015 - Generate a sortable timefield
        # Assume time is mm/dd/yyyy hh:mm:ss
        # Change to yyyymmdd-hhmmss-nnnnnn (nnnnnn = self.n)
        try:
            timeparts = re.split(r"[/: ]", self.time)
            mm = int(timeparts[0])
            dd = int(timeparts[1])
            yyyy = int(timeparts[2])
            h = int(timeparts[3])
            m = int(timeparts[4])
            s = int(timeparts[5])
            self.sorttime = f"{yyyy:4d}{mm:02d}{dd:02d}-{h:02d}{m:02d}{s:02d}-{n:06d}"
        except (IndexError, ValueError) as exc:
            if n != 1:
                raise ValueError(f"Invalid timestamp '{self.time}' on line {n}") from exc
            self.sorttime = f"00000000-000000-{n:06d}"
        # 27-12-2026 (bughunt HIGH-1): normalize case before alias mapping.
        # Raw lowercase codes ("mw" x196, "ap" x1 in cfr.tsv) passed the
        # KNOWN_DICTS check (done on d.upper()) but never matched the
        # rec.dict == dcode filter, silently vanishing from the
        # dictionaries/<DICT>/ per-dict outputs.
        dcode = oneline(parts[1]).upper()
        if dcode == "APES":
            dcode = "AE"
        elif dcode == "PWG2013":
            dcode = "PWG"
        self.dict = dcode
        self.lnum = oneline(parts[2])
        self.hw = oneline(parts[3])
        self.old = oneline(parts[4])
        self.new = oneline(parts[5])
        self.comment = oneline(parts[6])
        email = oneline(parts[7])
        self.email = email
        eparts = email.split(":")
        if len(eparts) >= 2:
            self.user = eparts[0]
            self.status = ":".join(eparts[1:])
        else:
            self.user = email
            self.status = ""
        self.user = self.user.strip()
        self.useradj = re.sub(r"@.*$", "", self.user)

    def listform(self):
        return [
            self.time, self.dict, self.lnum, self.hw,
            self.old, self.new, self.comment, self.useradj, self.status,
        ]


def outputrec(rec, i):
    outar = []
    date = rec.time.split(" ", 1)[0]
    out = f"Case {rec.n}: {date} dict={rec.dict}, L={rec.lnum}, hw={rec.hw}, user={rec.useradj}"
    outar.append(out)
    outar.append(f"old = {rec.old}")
    outar.append(f"new = {rec.new}")
    if rec.comment != "Typo":
        outar.append(f"comment = {rec.comment}")
    if rec.status == "":
        rec.status = "PENDING"
    outar.append(f"status = {rec.status}")
    outar.append("-" * 72)
    outar.append("")
    return outar


def generate_output(dcode, filename, recs, base_dir="."):
    allarr = []
    if dcode == "ALL":
        out = "Sanskrit Lexicon Correction Form History"
    else:
        out = f"Sanskrit Lexicon Correction Form History for {dcode}"
    allarr.append(out)
    today = datetime.date.today()
    allarr.append(f"As of {today.strftime('%B %d, %Y')}")
    idxpending = len(allarr)
    allarr.append("DUMMY")
    allarr.append("")

    npending = 0
    nfound = 0
    # recs is in ascending order of sorttime. Read backwards so newest is at the top.
    for i in range(len(recs) - 1, -1, -1):
        rec = recs[i]
        if dcode not in ("ALL", rec.dict):
            continue
        nfound += 1
        outar = outputrec(rec, i)
        for out in outar:
            allarr.append(out)
            if out == "status = PENDING":
                npending += 1

    allarr[idxpending] = f"{nfound} correction records, with {npending} PENDING"

    if dcode == "ALL":
        fileout = filename
    else:
        target_dir = os.path.join(base_dir, "dictionaries", dcode)
        fileout = os.path.join(target_dir, f"{dcode}_{os.path.basename(filename)}")
        if not os.path.isdir(target_dir):
            if os.path.exists(target_dir):
                raise NotADirectoryError(f"{target_dir} exists, but is not a directory")
            os.makedirs(target_dir, mode=0o755, exist_ok=True)

    with open(fileout, "w", encoding="utf-8") as fout:
        for out in allarr:
            fout.write(f"{out}\n")
    return npending


def adjust(filein, fileout, base_dir="."):
    n = 0
    recsin = []
    dictmap = {}
    with open(filein, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\r\n")
            n += 1
            rec = CFR(line, n)
            if n == 1:
                continue
            recsin.append(rec)
            dictmap.setdefault(rec.dict, []).append(rec)

    recs = sorted(recsin, key=lambda rec: rec.sorttime)
    for j, rec in enumerate(recs):
        rec.case = rec.n
        rec.n = j + 1

    npending = generate_output("ALL", fileout, recs, base_dir=base_dir)
    print(f"{n} lines read from {filein}")
    print(f"{npending} cases are pending")
    for d in dictmap:
        d_upper = d.upper()
        if d_upper not in KNOWN_DICTS:
            print(f"UNKNOWN DICTIONARY: {d_upper} {len(dictmap[d])}")
            for i, rec in enumerate(recs):
                if rec.dict == d:
                    for out in outputrec(rec, i):
                        print(out)
        else:
            generate_output(d_upper, fileout, recs, base_dir=base_dir)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 cfr_adj.py <input.tsv> <output.txt>", file=sys.stderr)
        sys.exit(2)
    adjust(sys.argv[1], sys.argv[2])
