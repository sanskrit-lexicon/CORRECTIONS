# Open Issue Triage Audit — `sanskrit-lexicon/CORRECTIONS`

_Snapshot date: 26-12-2026 · Total open issues: **83** · Read-only audit (no issues closed or relabeled automatically)._

## 1. Summary by Age & Labels

### Age distribution
| Year opened | Count | Share |
|---|---:|---:|
| 2014 | 8 | 9.6% |
| 2015 | 33 | 39.8% |
| 2016 | 13 | 15.7% |
| 2017 | 18 | 21.7% |
| 2018 | 2 | 2.4% |
| 2019 | 6 | 7.2% |
| 2020 | 2 | 2.4% |
| 2026 | 1 | 1.2% |
| **Total** | **83** | **100%** |

**82 of 83 open issues (98.8%) are from 2014–2020.** Eleven issues have no labels at all (including `#447`).

### Label distribution (multi-label issues counted per label)
| Label | Count |
|---|---:|
| `enhancement` | 19 |
| `Documentation` | 17 |
| `pre-correction` | 14 |
| `On hold` | 9 |
| `Correction submission` | 7 |
| `Bug` | 6 |
| `Research` | 2 |
| `question` | 2 |
| `IAST` | 1 |
| `help wanted` | 1 |

**Taxonomy drift:** The unified 9×3×4 org label/milestone set referenced in the prior `README.md` / `CLAUDE.md` does not exist on this repo; the only milestones are `Above all` (1 open), `Tertiary` (0), `January 2021` (0), `February 2021` (1 open), and `March 2021` (0).

## 2. Disposition Buckets

### A. Active 2026 — Route to `csl-corrections` / dict repos immediately (1)
- `#447` (2026-07-02, unlabeled): *Verified headword typo candidates across 11 dictionaries — batch from SanskritSpellCheck triage* (120 tier-A candidates: 92 proposed + 17 scan-first + 11 editorial; already includes `DROP` for fixed SHS `kARqapfzwa` and `DNF` for YAT `RiS`→`niS`).
  - **Action:** Split accepted scan-verified subsets into `csl-corrections` dated batches / per-dict PRs, then close `#447` with links.

### B. Recently touched questions — Confirm & close/migrate (2)
- `#292` (2016-04-23, updated 2026-06-27, `question`): Question about multi-word headwords.
- `#14` (2014-10-14, updated 2026-06-27, `question`): Surplus Addenda at Corrigenda Pages (MD).

### C. Correction submissions & bugs — Re-verify against `csl-orig` HEAD (13 labeled + 10 unlabeled dict-specific)
- **`Correction submission` (7):** `#419` (PW IAST, updated 2023-07-25), `#373` (PUI `liMgins`), `#372` (PE SLP1), `#370` (MW72 hiatus), `#348` (SKD 11 questionable), `#121` (MW HxA), `#22` (MW `pāri--jāta...`).
- **`Bug` (6):** `#431` (hyphen at EOL), `#359` (ACC subject desc), `#358` (rare MW hw error), `#357` (ACC abnormal `<P>` tags), `#351` (KRM devanagari), `#307` (VCP `hw0.txt`).
- **Unlabeled dict-specific (10):** `#439` (AP/AP90 160 pending), `#421` (MWE `v` vs `b`), `#349` (`skd.xml`), `#347` (SHS separate meanings), `#341` (`sh` in `sanhw1`), `#336` (AP vs AP90 part 3), `#324` (PWG transliteration font), `#255` (IEG foreign hw), `#254` (identifying correctly spelled hw), `#245` (AP scoping).
  - **Action:** Run a scripted HEAD check against `csl-orig` / `hwnorm1`; close already-fixed items with commit pointers, migrate still-valid items to `csl-corrections` or the target dictionary repo.

### D. `pre-correction` research & anomaly-detection batches (14)
- `#344` (BUR alpha mismatch), `#342` (BUR accents), `#328` (AP90 loose IAST nasals), `#325` (MW `CAyA` example), `#310` (misc `pwg.txt`), `#199` (ध/घ confusion), `#197`/`#196`/`#195` (SKD 3/2/1-grams), `#193`/`#192` (abnormending 3/1 letters), `#183` (Fishy Ending #1), `#173`/`#172` (Convention 6.2/6.1).
  - **Action:** Treat as historical provenance for Year 3 benchmark error classes; close any already completed during 2016–2026 correction waves.

### E. Documentation & scholarly reference threads (17 labeled `Documentation` — 2 overlap with `enhancement`)
- `#438` (INM), `#420` (BUR IAST), `#309` (description errors), `#293` (alphabetic misordering), `#260` (BHS verbforms), `#213` (`k1k2clash`), `#210` (PW `ls`/Deutsch), `#198` (similar orthography), `#191` (adverb marking), `#185` (ngrams), `#178` (fishy endings stats), `#155` (`upd.txt` format), `#153` (NO CHANGE list), `#151` (`o` vs `O`), `#46` (methods to ID errors), `#43` (dict conventions), `#31` (accents & hyphens).
  - **Action:** Extract durable conventions into `csl-corrections/docs/` or `csl-guides/`; keep index links rather than open 10-year-old issues.

### F. `On hold` legacy items (9)
- `#118` (PD IAST-Deva), `#117` (ApteSE HW), `#107` (duals/plurals), `#102` (PWK Devanagari commas), `#99` (homonyms), `#97` (INM multi-word hw), `#27` (MW addendum), `#18` (klassische deutsche Rechtschreibung), `#5` (CCS missing data after `skanDas`).
  - **Action:** Re-check `#5` (missing data) and `#102`/`#118` against `csl-orig` HEAD; close or re-home remaining items under maintainer sign-off (`@DECIDE-4`).

### G. Workflow / Meta `enhancement` items (17 excluding `#43`/`#420` counted above)
- `#432` (abbreviations), `#428` (headword cross-refs), `#427` (`vfttitA`/`vfttitva` MW), `#426` (AP90 subhw misordering), `#356` (`` `,#}` `` in `acc.txt`), `#355` (ACC period after hw), `#353` (MW `<shortlong/>`), `#350` (PWG ref markup), `#317` (follow-up mail), `#181` (Dec 2015 Todo list), `#161` (prefixed forms under root), `#143` (abbrv lists, upd 2025-01-22), `#142` (resource links), `#139` (`o` vs `O` crowdsourcing), `#136` (`o` vs `O` sorting), `#133` (PWG alternate hw), `#128` (image links to factual errors).
  - **Action:** Close superseded workflow items (`#181`, `#317`, `#139`, `#128`) pointing to `csl-corrections`; verify dict-specific markup items (`#356`, `#355`, `#353`, `#350`, `#426`, `#427`) against `csl-orig`.

## 3. Recommended Execution Order

1. **Immediate:** Triage & migrate `#447`, `#292`, `#14`.
2. **Wave 1 (Q1 2027):** Verify the 6 `Bug` + 7 `Correction submission` + `#5` (missing CCS data) against `csl-orig` HEAD.
3. **Wave 2 (Q1 2027):** Close superseded workflow items (`#181`, `#317`, `#128`, `#139`) with pointers to `csl-corrections`.
4. **Wave 3 (Q2 2027):** Distill durable `Documentation` / `Research` threads into docs and close issues cleanly.

---

_Dr. Mārcis Gasūns_
