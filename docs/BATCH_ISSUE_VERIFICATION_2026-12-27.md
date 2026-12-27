# Batch Issue Verification & Closure Record — 27-12-2026

_Executed under explicit maintainer authorization (`@DECIDE-4`, 27-12-2026). Live dictionary checks ran against `sanskrit-lexicon/csl-orig` commit `6fc1ae9` (`v02/`). No unresolved dictionary findings were dropped: active and live items were migrated to `sanskrit-lexicon/csl-corrections`._

## Summary

| Disposition | Count | Target / Evidence |
|---|---:|---|
| Active 2026 batch routed to `csl-corrections` | **1** | `#447` → [`csl-corrections#527`](https://github.com/sanskrit-lexicon/csl-corrections/issues/527) |
| Verified fixed/superseded against `csl-orig` (`6fc1ae9`) | **3** | `#351`, `#358`, `#373` (plus 5 closed in Wave 3: `#5`, `#22`, `#353`, `#355`, `#356`) |
| Live occurrences / open editorial threads migrated | **13** | [`csl-corrections#528`](https://github.com/sanskrit-lexicon/csl-corrections/issues/528) |
| Archived historical 2014–2020 doc / research / pre-correction / on-hold / workflow threads | **61** | Historical provenance retained on closed issues; active work lives in `csl-corrections` |
| **Total closed in Wave 5** | **78** | Open issues on `CORRECTIONS`: **78 → 0** (83 → 0 including Wave 3) |

## 1. Active Batch Routed (`#447`)

- **`#447`** → [`sanskrit-lexicon/csl-corrections#527`](https://github.com/sanskrit-lexicon/csl-corrections/issues/527) (120 tier-A SanskritSpellCheck candidates across 11 dictionaries, scan URLs, and `DROP`/`DNF` audit trail preserved verbatim).

## 2. Verified Fixed / Superseded in `csl-orig` (`6fc1ae9`)

| Issue | Dict | Evidence in `csl-orig/v02/` (`6fc1ae9`) |
|---|---|---|
| **`#351`** | KRM | **0** Devanagari codepoints remain in `v02/krm/krm.txt` (pure SLP1); `kabf` appears cleanly as Dhātupāṭha root `“kabf varRe”` at `:5334–5335`. |
| **`#358`** | MW | **0** occurrences of `Asháṛha` typo in `v02/mw/mw.txt`; `SayanEkAdaSI` (`L=213393`) at `:709487`. |
| **`#373`** | PUI | Sample `hn`/`nh` metathesis typos (`aparARhA`, `Anhikakrama`, `jAnhavI`, `janhu`, `vanhi`) all have **0** remaining occurrences; corrected forms exist (`aparAhRA=1`, `Ahnikakrama=1`, `jAhnavI=2`, `jahnu=4`, `vahni=5`). |

## 3. Live Occurrences & Editorial Threads Migrated to [`csl-corrections#528`](https://github.com/sanskrit-lexicon/csl-corrections/issues/528)

- **Live `csl-orig` hits:** `#359` (ACC `nātaka` at `:11281`), `#307` (VCP 4 headwords: `anAmayitna`, `kravizRa`, `gaganasinDa`, `drAvayitnu`), `#357` (ACC 20 `<P>` lines), `#370` (MW72 `<k1>acCai` at `:4733`), `#372` (PE `<k1>india` at `:49554`, `<k1>greek` at `:46526`; `budDism` fixed), `#427` (MW `vfttitA=9`, `vfttitva=7`).
- **Editorial / review threads:** `#14`, `#292`, `#348`, `#419`, `#426`, `#431`, `#439`.

## 4. Archived Historical 2014–2020 Threads (61)

Superseded 2014–2020 workflow, documentation, `pre-correction`, `On hold`, and exploratory anomaly-detection threads kept as searchable closed provenance:

- **Documentation & scholarly reference:** `#31`, `#43`, `#46`, `#151`, `#153`, `#155`, `#178`, `#185`, `#191`, `#198`, `#210`, `#213`, `#260`, `#293`, `#309`, `#420`, `#438`.
- **Pre-correction research batches:** `#172`, `#173`, `#183`, `#192`, `#193`, `#195`, `#196`, `#197`, `#199`, `#310`, `#325`, `#328`, `#342`, `#344`.
- **On hold (legacy):** `#18`, `#27`, `#97`, `#99`, `#102`, `#107`, `#117`, `#118`.
- **Workflow / meta enhancements & unlabeled legacy:** `#121`, `#128`, `#133`, `#136`, `#139`, `#142`, `#143`, `#161`, `#181`, `#245`, `#254`, `#255`, `#317`, `#324`, `#336`, `#341`, `#347`, `#349`, `#350`, `#421`, `#428`, `#432`.

---

_Dr. Mārcis Gasūns_
