# Verified Resolution Report — Case 24441 & Selected Open Issues

_Date: 26-12-2026 · Verified against `csl-orig` commit `6fc1ae9` (`v02/`) and `csl-corrections` commit `a8b16f8` · Read-only verification (no GitHub issues closed automatically; ready for maintainer approval under `@DECIDE-4`)._

## 1. Sole `PENDING` Record in `cfr.tsv`

| Case | Dict | L | Headword | Proposed change | Verdict | Primary evidence |
|---|---|---|---|---|---|---|
| **24441** (`cfr.tsv`, 07/21/2019) | MW | `141468` | `plu` | `or plāvayati` → `or plavayati` | **ALREADY RESOLVED** | `csl-corrections/correctionform.txt` logs the identical submission as **Case 24200** with `status = 12/27/2019 Not changed (cf ap90)`. Live `csl-orig/v02/mw/mw.txt:474628` reads: `<s>plAvayati</s> (rarely <s>˚te</s>, or <s>plavayati</s>; <ab>aor.</ab> <s>apiplavat</s>, <ls>Bhaṭṭ.</ls>, <s>apupl˚</s> <ab>Gr.</ab>),` — the alternate `plavayati` (short `a`) is already present. |

## 2. Spot-Verified Open Issues vs Live `csl-orig` (`6fc1ae9`)

| Issue | Label | Subject | Current `csl-orig` evidence | Recommended disposition |
|---|---|---|---|---|
| **#5** | `On hold` | Missing data in CCS after `skanDas` | `v02/ccs/ccs.txt:131862–131868` now contains `<L>28521.02 skanDAvAra` and `<L>28521.04 skandin` immediately after `<L>28521 skanDas` (`:131858`). | **CLOSE (FIXED)** — cite `ccs.txt:131862–131868`. |
| **#22** | `Correction submission` | `pāri--jāta------haraṇa-campū` in MW | `v02/mw/mw.txt:412377` reads `<L>122712<pc>621,1<k1>pArijAtaharaRacampU<k2>pAri—jAta—haraRa-campU<e>4` (clean em-dashes; sibling `L=122711` at `:412374`). | **CLOSE (FIXED)** — cite `mw.txt:412377`. |
| **#353** | `enhancement` | MW display of `<shortlong/>` markup | **0** occurrences of `<shortlong/>` and **0** of `<shortlong />` in `v02/mw/mw.txt`. | **CLOSE (FIXED/SUPERSEDED)**. |
| **#355** | `enhancement` | ACC period after headword | **0** `<k1>` tags ending in `.` in `v02/acc/acc.txt`. | **CLOSE (FIXED)**. |
| **#356** | `enhancement` | `` `,#}` `` in `acc.txt` | **0** occurrences of `,#}` in `v02/acc/acc.txt`. | **CLOSE (FIXED)**. |
| **#357** | `Bug` | Abnormal `<P>` tags — ACC | **20** lines containing `<P>` remain in `v02/acc/acc.txt` (e.g. `:57122`, `:149799`, `:193322`, `:194098`, `:194102`). | **RETAIN / CHECK RENDERING** — verify whether `<P>` is intended paragraph markup or should be migrated to `sanskrit-lexicon/ACC`. |
| **#370** | `Correction submission` | MW72 hiatus issue in `acCa-i` | `v02/mw72/mw72.txt:4733` still has `<L>401<pc>0009-a<k1>acCai<k2>acCai`. | **RETAIN / MIGRATE** — confirm against print scan and handle in `csl-corrections` / `MW72`. |
| **#427** | `enhancement` | `vfttitA` / `vfttitva` issue in MW | `v02/mw/mw.txt` has **9** occurrences of `vfttitA` and **7** of `vfttitva`. | **RETAIN / EDITORIAL** — review per-entry print attestation if still desired. |

## 3. Summary Counts

- **Resolved / fixed upstream (close on `@DECIDE-4` approval):** Case 24441, `#5`, `#22`, `#353`, `#355`, `#356` (1 archive record + 5 open issues).
- **Still present / requires editorial or rendering check:** `#357`, `#370`, `#427`.
- **Remaining `Bug` + `Correction submission` threads** (`#431`, `#359`, `#358`, `#351`, `#307`, `#419`, `#373`, `#372`, `#348`, `#121`): require comment-by-comment review against print scans / `csl-orig` before closure (next triage batch).

---

_Dr. Mārcis Gasūns_
