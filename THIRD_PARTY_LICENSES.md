_Created: 28-12-2026 · Last updated: 28-12-2026_

# Third-party material and its licences

The root [LICENSE](https://github.com/sanskrit-lexicon/CORRECTIONS/blob/main/LICENSE) is CC BY-SA 4.0. The items below come with their own
notices, or with none. **Do not assume the root licence covers them.** This file
records what was found in the tree; it grants and changes no rights, and it is
not a legal review.

`tests/test_third_party_licenses.py` checks that every path below exists and that
every bundled `COPYING*` file is listed.

## Items that carry a notice

| Path | Origin and authors, as stated in the files | Licence, as stated in the files |
|---|---|---|
| `scripts/transcoder.py` | Jim Funderburk (2011), PHP recoding of Java code by Ralph Bunker; ported to Python 3 | GPL (no version given); the original notice kept in the same header says CC BY-NC-SA 3.0 |
| `dict-de_de-1901_oldspell_2014-02-21/de_DE_OLDSPELL/` | Bjoern Jacke, Franz Michael Baumann, Rüdiger Brünner (German spelling dictionary, 1901 rules) | GPL v2, GPL v3 or OASIS distribution agreement 0.1 ([affix header](https://github.com/sanskrit-lexicon/CORRECTIONS/blob/main/dict-de_de-1901_oldspell_2014-02-21/de_DE_OLDSPELL/de_DE_OLDSPELL.aff)) |
| `dict-de_de-1901_oldspell_2014-02-21/de_DE_OLDSPELL/COPYING_GPLv2.txt` | licence text | GPL v2 |
| `dict-de_de-1901_oldspell_2014-02-21/de_DE_OLDSPELL/COPYING_GPLv3.txt` | licence text | GPL v3 |
| `dict-de_de-1901_oldspell_2014-02-21/de_DE_OLDSPELL/COPYING_OASIS.txt` | licence text | OASIS distribution agreement 0.1 |
| `dict-de_de-1901_oldspell_2014-02-21/hyph_de_DE_OLDSPELL/` | Marco Huggenberger, Daniel Naber, Karl Zeiler; based on TeX `dehyphn.tex` | LGPL 2 for the adaptation; the header says the TeX source tables are under the LPPL |
| `dict-de_de-1901_oldspell_2014-02-21/hyph_de_DE_OLDSPELL/COPYING_LGPL_v2.0.txt` | licence text | GNU Library GPL v2 |
| `dict-de_de-1901_oldspell_2014-02-21/thes_de_DE_v2/` | OpenThesaurus, Daniel Naber; the `.dat` data file is in Release [`archive-assets-v0.2.0`](https://github.com/sanskrit-lexicon/CORRECTIONS/releases/tag/archive-assets-v0.2.0) | LGPL 2.1 or later ([readme](https://github.com/sanskrit-lexicon/CORRECTIONS/blob/main/dict-de_de-1901_oldspell_2014-02-21/thes_de_DE_v2/th_de_DE_v2_readme.txt)) |
| `dict-de_de-1901_oldspell_2014-02-21/thes_de_DE_v2/COPYING_LGPL_v2.1.txt` | licence text | LGPL 2.1 |

The other `transcoder.py` files under `dictionaries/`, `ngram/` and `dhaval/` are
short shims that load `scripts/transcoder.py`; they contain none of its code.

## Items with no licence recorded

No licence or permission for these is recorded in this repository. Treat their
reuse rights as **unknown**.

| Path | What is known |
|---|---|
| `61267-Sanskrit-Catalan-Words-List.txt` | Sanskrit word list, described by its file name as Sanskrit–Catalan; added 24-08-2016. No author or source is named in the file. |
| `Kochergina-1987_29007.txt` | Word list whose file name cites Kochergina 1987; added 22-01-2015 in a commit titled "Sanskrit-Russian dictionary cleanup". We infer it comes from V. A. Kochergina's Sanskrit–Russian dictionary, a modern work that may be in copyright. |
| `correction_form_app/correction_form.css` | Its header says it was copied from a Google Forms stylesheet on 11-06-2015. |
| `correction_form_app/correction_form_thankyou.css` | Minified stylesheet of `.ss-*` classes; no header. We infer it also comes from Google Forms. |
| `correction_form_app/correction_form_thankyou_mobile.css` | Same as above. |

## Not covered

Dictionary text and data derived from the Cologne Digital Sanskrit Dictionaries,
the other Release assets (including `SanDicDB.zip`), and Python packages that
scripts import but that are not bundled here were not audited. The XML
transliteration tables read by `transcoder.py` contain no licence or copyright
wording.

_Dr. Mārcis Gasūns_
