# This Python file uses the following encoding: utf-8
"""Canonical Python version of CDSL transcoder (Python 3 + defusedxml).

Consolidated from 14 legacy copies across this repository (12 identical 9,385 B
copies under dictionaries/* and 2 identical 11,787 B copies under ngram/ and
dhaval/descriptionerrors/). Preserves the newer superset behavior (including
deva_slp1 empty-<in> handling and raw regex lookahead patterns).
"""

__program_name__ = "transcoder.py"
__author__ = "Jim Funderburk"
__email__ = "funderburk1@verizon.net"
__copyright__ = "Copyright 2011, Jim Funderburk"
__license__ = "GPL http://www.gnu.org/licenses/gpl.txt"
__date__ = "2011-12"

# Original notice:
# Jim Funderburk recoding into php of Java code developed by Ralph Bunker.
# Originally made available under Creative Commons Attribution Non-Commercial
# Share Alike 3.0 (CC-BY-NC-SA-3.0). Consolidated on Dec 26, 2026 to Python 3
# with defusedxml.ElementTree (eliminating 14 Semgrep use-defused-xml alerts).

import os
import re

import defusedxml.ElementTree as ET

transcoder_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "transcoder")
transcoder_fsmarr = {}
transcoder_from = ""
transcoder_to = ""


def to_unicode(x):
    if x == r"\u":
        return x
    if re.match(r"\\u", x):
        ans = ""
        for z in re.split(r"\\u", x):
            if not z:
                continue
            z1, z2 = (z[:4], z[4:]) if len(z) > 4 else (z, "")
            ans += chr(int(z1, 16)) + z2
        return ans
    return x


vowel_signs = [
    "\u094d", "\u093e", "\u093f", "\u0940", "\u0941", "\u0942", "\u0943",
    "\u0944", "\u0962", "\u0963", "\u0947", "\u0948", "\u094b", "\u094c",
]
vowel_signs_unicode = [to_unicode(vs) for vs in vowel_signs]


def transcoder_fsm(sfrom, to):
    global transcoder_dir, transcoder_fsmarr
    fromto = f"{sfrom}_{to}"
    if fromto in transcoder_fsmarr:
        return

    filein = os.path.join(transcoder_dir, f"{fromto}.xml")
    if not os.path.exists(filein):
        return

    tree = ET.parse(filein)
    xml = tree.getroot()
    start = xml.attrib["start"]
    fsm = {"start": start}
    fsmentries = []

    for e in list(xml):
        if e.tag != "e":
            continue
        x = e.find("in")
        inval = x.text or ""
        conlook = False
        match = re.match(r"^([^/]+)/\^", inval)
        if match:
            if fromto not in ("slp1_deva", "hkt_tamil", "deva_slp1"):
                continue
            inval = match.group(1)
            conlook = True

        start_states = re.split(",", e.find("s").text)
        outval = e.find("out").text
        if outval is None:
            outval = ""
        x_next = e.find("next")
        next_state = x_next.text if x_next is not None else start_states[0]

        fsmentry = {
            "starts": start_states,
            "in": to_unicode(inval),
            "out": to_unicode(outval),
            "next": next_state,
            "inraw": inval,
            "outraw": outval,
        }
        if conlook:
            fsmentry["regex"] = fromto
        fsmentries.append(fsmentry)

    fsm["fsm"] = fsmentries
    states = {}
    for ientry, fsmentry in enumerate(fsmentries):
        inval = fsmentry["in"]
        c = inval[0] if inval else inval
        states.setdefault(c, []).append(ientry)

    fsm["states"] = states
    transcoder_fsmarr[fromto] = fsm


def transcoder_processString_match(line, n, m, fsmentry):
    edge = fsmentry["in"]
    nedge = len(edge)
    j = n
    k = 0
    while j < m and k < nedge:
        if line[j] == edge[k]:
            j += 1
            k += 1
        else:
            return ""
    if k != nedge:
        return ""
    match = edge
    if "regex" not in fsmentry:
        return match

    n1 = n + len(match)
    if n1 == m:
        return match
    d = line[n1]
    rule = fsmentry["regex"]
    if rule == "slp1_deva":
        return match if re.match(r"[^aAiIuUfFxXeEoO^/\\]", d) else ""
    if rule == "tamil":
        return match if re.match(r"[^aAiIuUeEoO]", d) else ""
    if rule == "deva_slp1":
        for vowel_sign1 in vowel_signs_unicode:
            found = True
            for j, ch in enumerate(vowel_sign1):
                k = n1 + j
                if k >= m or ch != line[k]:
                    found = False
                    break
            if found:
                return ""
        return match
    return ""


def transcoder_processString(line, from1, to):
    if from1 == to:
        return line
    fromto = f"{from1}_{to}"
    if fromto not in transcoder_fsmarr:
        transcoder_fsm(from1, to)
        if fromto not in transcoder_fsmarr:
            return line
    fsm = transcoder_fsmarr[fromto]
    current_state = fsm["start"]
    fsmentries = fsm["fsm"]
    states = fsm["states"]
    n = 0
    result = []
    m = len(line)
    while n < m:
        c = line[n]
        if c not in states:
            result.append(c)
            current_state = fsm["start"]
            n += 1
            continue
        nbest = 0
        best_fe = None
        for isub in states[c]:
            fsmentry = fsmentries[isub]
            if current_state not in fsmentry["starts"]:
                continue
            match = transcoder_processString_match(line, n, m, fsmentry)
            if len(match) > nbest:
                nbest = len(match)
                best_fe = fsmentry
        if best_fe is not None:
            result.append(best_fe["out"])
            n += nbest
            current_state = best_fe["next"]
        else:
            result.append(c)
            current_state = fsm["start"]
            n += 1
    return "".join(result)


def transcoder_processElements_callback(match):
    return transcoder_processString(match.group(1), transcoder_from, transcoder_to)


def transcoder_processElements(line, from1, to, tagname):
    global transcoder_from, transcoder_to
    transcoder_from = from1
    transcoder_to = to
    regex = f"<{tagname}>(.*?)</{tagname}>"
    return re.sub(regex, transcoder_processElements_callback, line)


def transcoder_set_dir(directory):
    global transcoder_dir
    path = os.path.abspath(directory)
    if os.path.exists(path):
        transcoder_dir = path
    return transcoder_dir


def transcoder_get_dir():
    return transcoder_dir
