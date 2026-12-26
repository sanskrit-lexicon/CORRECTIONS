# TRIAGE — sanhw1 corpus-generation reconciliation + corrupted-row verdicts

_Dated: 24-12-2026 · Corrected: 26-12-2026 (v3, V1 shape census — see §8) · Handoff: H9340 (OxAlpha lane, executor GLM `glm-5.3-flash`) · Scope: this note only; no data rows edited; no hwnorm1 index regeneration._

_Exec claim: `refs/heads/claims/H9340.20261224T0413Z`. Mission: [Uprava/handoffs/H9340](https://github.com/gasyoun/Uprava/blob/main/handoffs/H9340-OxAlpha_CORRECTIONS_sanhw1-corpus-reconciliation_23.12.26.md)._

## 1. The two generations (git truth)

| Generation | File | Last commit touching it | Rows (verified live) |
|---|---|---|---|
| **hwnorm1-gen** | [`hwnorm1/sanhw1/sanhw1.txt`](https://github.com/sanskrit-lexicon/hwnorm1/blob/main/sanhw1/sanhw1.txt) | `1a743c3` 10-12-2026 ("Regenerated … as on 20261210-043114"); prior `4a80a35` 09-08-2026 | **470,843** (Aug-9 snapshot: 470,839 — the Dec regen added 4 rows net) |
| **CORRECTIONS-gen** | [`sanhw1/sanhw1.txt`](https://github.com/sanskrit-lexicon/CORRECTIONS/blob/main/sanhw1/sanhw1.txt) | `672d634` **09-07-2019** ("headword spelling change in PWG (siha -> siMha)") | **431,510** |

Mission fact drift, recorded honestly: the mission cites hwnorm1-gen "committed 09-08-2026" (that snapshot existed; the file was since regenerated 10-12-2026, 470,839 → 470,843) and CORRECTIONS-gen as a "working copy Aug 2026" — **does not reproduce**: the last commit touching the file is 09-07-2019. Both row counts cited by the mission match the live files exactly.

Delta: **39,333 lines** (470,843 − 431,510). At unique-key level: **40,229 keys exist only in hwnorm1-gen**, **896 keys only in CORRECTIONS-gen** (40,229 − 896 = 39,333 ✓). (Cross-family verifier confirms: common keys 430,614; snapshot diff Aug-9→Dec-10 = +13/−9 lines gross, +7/−3 keys.)

## 2. Delta classified by dictionary

Generating one-liners (stdlib, no third-party deps; both files UTF-8, no BOM — checked `head -c 3` before analysis):

```sh
# key-level delta by dict (partition on first ':', dict codes split on [;,])
python - <<'EOF'  # load both files into {key: set(dicts)}; delta = keys not in the other; Counter over dict codes
EOF
grep -c ':FRI$'  hwnorm1/sanhw1/sanhw1.txt          # 928
grep -c 'FRI'    hwnorm1/sanhw1/sanhw1.txt          # 7,775 rows attribute FRI
grep -c 'FRI'    CORRECTIONS/sanhw1/sanhw1.txt      # 0
grep -c 'ABCH'   CORRECTIONS/sanhw1/sanhw1.txt      # 0
grep -c '_'      hwnorm1/sanhw1/sanhw1.txt          # 2 (both ABCH, see V5/V6)
grep -c '˚'      hwnorm1/sanhw1/sanhw1.txt          # 1 (V4)
```

### 2a. In-hwnorm1-gen-only keys (40,229), by dictionary attribution — 33 dict codes, 42,035 attributions total (multi-dict keys count once per dict)

| dict | keys | | dict | keys | | dict | keys |
|---|---|---|---|---|---|---|---|
| AP | 25,142 | | BEN | 457 | | MW | 177 |
| LRV | 8,940 | | PWKVN | 453 | | LAN | 135 |
| PW | 2,382 | | ABCH | 417 | | ACSJ | 52 |
| AP90 | 1,146 | | ARMH | 214 | | PUI | 19 |
| FRI | 957 | | ACPH | 211 | | INM | 17 |
| GRA | 713 | | | | | ACC/KRM/PWG/MW72/SHS/PE/IEG/SKD | 14+11+9+9+8+7+5+4 |
| NMMB | 519 | | | | | SCH/VCP/YAT/BUR/BHS/STC/BOP/MCI | 3+3+3+2+2+2+1+1 |

(First edition of this table omitted the last 8 codes / 17 attributions — corrected per the cross-family verifier; tail-cell sums: 14+11+9+9+8+7+5+4 = 67, 3+3+3+2+2+2+1+1 = 17; grand total 42,035.)

Reading: the mass is **post-2019 csl-orig headword supply** — dictionaries added to the Cologne install after CORRECTIONS-gen was frozen (LRV 2022 · ABCH/ACPH/ACSJ 2023 · FRI 2025 · NMMB 2026, plus ARMH/PWKVN/LAN-class 2020 additions that the 2019-era `san_spc_dicts`/`dictyear` lists in CORRECTIONS `sanhw1.py` never carried), and 2019→2026 correction-wave headword additions to the old core (AP 25,142 · PW 2,382 · AP90 1,146 · MW 177 · GRA 713).

### 2b. In-CORRECTIONS-gen-only keys (896), by dictionary attribution

Top: MW 234 · SHS 151 · MW72 97 · AP 68 · PUI 67 · YAT 42 · AP90 41 · INM 32 · PW 29 · VCP 20 · GRA 19 · (16 more dicts, 27 codes total).

Reading: these are **2019-era spellings since renamed/deleted upstream** — sample `akaraRA`, `akaruRA`, `akarRA`, `akarRADAra`, `akArRAvezwakika`, `akroSanIya`, `akzaRA`, `akzIyamAna` (vocalic-R / kṣ-class alternates that the post-2019 correction waves normalized away). They are genuinely absent from hwnorm1-gen; listed here so nothing is silently dropped.

## 3. Authoritative generation for hwnorm1c production — statement

**hwnorm1-gen is authoritative.** Why:

1. **It is the production base.** The hwnorm1 pipeline reads exactly this file: `python3 sanhw1.py sanhw1.txt` → `python3 hwnorm1c.py sanhw1.txt hwnorm1c.txt` (hwnorm1 `sanhw1/readme.txt`), feeding `hwnorm1c.sqlite` → `csl-apidev/simple-search`.
2. **It is current; CORRECTIONS-gen is a 7.5-year-old frozen snapshot** (last data commit 09-07-2019). Switching production to CORRECTIONS-gen would silently drop ~39.3k lines of current csl-orig headword supply, including the whole LRV/ABCH/ACPH/ACSJ/FRI/NMMB dictionary supply.
3. **Every corpus-level defect found in hwnorm1-gen is enumerated in §4** (8 verdicts; all small: 928 FRI-only rows of which 4 carry non-SLP1 `<k1>` keys — the remaining 924 are valid-SLP1 headwords — 1 placeholder, 1 roman numeral, 1 ring-above key, 2 underscore keys, 1 dual-comma key, 2 whitespace rows) and none of them requires a generation switch — they are triaged in place and owed to upstream source/build fixes.

CORRECTIONS-gen keeps its role as the 2019 historical snapshot (its 896-only keys document the pre-2019 spelling surface); it should not be fed to hwnorm1c production.

## 4. Corrupted-row triage — verdict per row (no row silently dropped)

Mission named 8 verdict units. Evidence layers: hwnorm1-gen line numbers (this regen), the reorganized `csl-orig` install (`v02/<dict>/`, upstream HEAD), and git history of both repos.

### V1 — FRI corpus class (FRI-only garbage): **KNOWN-BAD — annotate; upstream fix owed**
- FRI = **Friš, Олдржих — Sanskrit Reader / Sanskrtská čítanka (Москва: АБВ, 2015, T. 2)**, digitized Feb-2025 (hwnorm1 `sanhw1.py`: `dictyear["FRI"]="2025"`; repo `sanskrit-lexicon/FRI`).
- Census: **7,775** rows attribute FRI; **928** are FRI-only keys (`grep -c ':FRI$'`). **Corrected 26-12-2026 (v3):** of the 928, **4** carry non-SLP1 characters — `Aptor..`, `cOs.`, `IV`, `SEla,SElI`; the other **924** are all-SLP1-letter strings. Uppercase is normal SLP1 (87.0% of all 470,843 corpus keys carry uppercase; 625 of the 629 uppercase-carrying FRI-only keys use only SLP1 letters and their IAST gloss lines match: `atiBrama` = atibhrama fri.txt:811, `aDIte` = adhīte :6136, `aDomastaka` = adhomastaka :1315, `atisOhArda` = atisauhārda :859) — the v2 sentence calling 629 uppercase keys OCR mis-maps and the "~738 garbage-shaped" count were wrong (see §8).
- Named non-SLP1 keys present: `Aptor..:FRI` (line 142027), `cOs.:FRI` (line 216424, dotted), `IV:FRI` (line 149353; see V3), `SEla,SElI:FRI` (line 415083; see V7).
- Source check: upstream `csl-orig/v02/fri/fri.txt` **carries the garbage in its key supply** — `Aptor..` at line 5443, `cOs.` at :28936, `IV` at :39235, held as `<k1>`/`<k2>` elements (0 `<key>` elements, 8,155 `<k1>`/`<k2>` pairs — per the deepseek cross-family verifier over upstream HEAD); only `???:IEG` has no upstream source line. An earlier check against a **stale local clone** of `fri.txt` wrongly reported absence — corrected here. The garbage is therefore **source-carried** in the FRI `<k1>`/`<k2>` digitization and passes through the hw2 build into the corpus.
- Verdict: **4 non-SLP1 `<k1>` keys known-bad at the source layer** (`Aptor..` fri.txt:5443, `cOs.` :28936, `IV` :39235, `SEla,SElI` :40135) + V3/V7; all other FRI-only keys are valid SLP1 headwords. **Fix owed upstream** (sanskrit-lexicon/FRI digitization / its hw2 build) — filed as [sanskrit-lexicon/FRI#29](https://github.com/sanskrit-lexicon/FRI/issues/29) 26-12-2026; out of this handoff's edit scope. CORRECTIONS-gen carries **0** FRI rows by design (its 2019 dictionary list predates FRI), so no CORRECTIONS data fix applies.
- Mission fact drift: "FRI (1,461 rows)" **does not reproduce** — 928 FRI-only / 7,775 FRI-attributed, identical at both the 09-08-2026 (`4a80a35`) and 10-12-2026 snapshots. No natural census yields 1,461.

### V2 — `???:IEG`: **KNOWN-BAD — annotate**
- 1 row (hwnorm1-gen line 3), key is a literal placeholder string; attributed to IEG (Indian Epigraphical Glossary); **no upstream source line found** (absent from the upstream IEG key supply per the verifier). Placeholder survived the hw2 build. Upstream IEG build fix owed; annotate; no CORRECTIONS edit (0 `???` rows there).

### V3 — `IV:FRI`: **KNOWN-BAD — annotate**
- 1 row (line 149353); roman-numeral key inside the V1 FRI class; **source-carried** (upstream `fri.txt:39235`). Same disposition as V1.

### V4 — `durb˚:BEN` (the mission's "durb-ring"): **SOURCE-CONVENTION KEY — annotate known-bad-as-key**
- The mission transcribed the **ring-above character (˚, U+02DA)** as "-ring". 1 row (line 245030) in hwnorm1-gen, 0 in CORRECTIONS-gen (`grep -c '˚'` = 1 / 0). Benfey's own abbreviation convention (durb˚ = reference to durbh-), i.e. faithful to the source's headword style, but non-SLP1 as a corpus key.
- Disposition: belongs to the non-SLP1 pass-through lane — cross-ref the sibling handoffs **H9338** (non-SLP1 pass-through invariant) and **H9339** (non-SLP1 census row in DATA_STATEMENT). No edit here.

### V5 — `rASi_udaya:ABCH` (line 360913): **SOURCE-VERBATIM — faithful pass-through; annotate non-SLP1**
- Evidence: `csl-orig/v02/abch/abch.txt:935` — `<eid>433<syns><s>lagna-klI,rASi_udaya-puM</s>` — the underscore spelling is ABCH's own compound notation. The corpus row is a faithful pass-through, non-SLP1-as-key. Same lane as V4 (H9338/H9339). No edit.

### V6 — `savitf_pAripArSvaka:ABCH` (line 439963): **SOURCE-VERBATIM — faithful pass-through; annotate non-SLP1**
- Evidence: `csl-orig/v02/abch/abch.txt:826` — `<eid>395<syns><s>savitf_pAripArSvaka-puM</s>`. Same verdict as V5. These are the **only** 2 underscore keys in the whole 470,843-row corpus (`grep -c '_'` = 2) — a bounded, enumerated class.

### V7 — `SEla,SElI:FRI` (line 415083): **KNOWN-BAD build artifact — annotate**
- Dual-key comma row attributed FRI-only; the real headwords exist separately with full attribution (`SEla:ABCH,AP,AP90,ARMH,BEN,BHS,BOP,BUR,CAE,CCS,IEG,INM,LRV,MD,MW,MW72,NMMB,PW,PWG,PWKVN,SCH,SHS,STC,VCP,WIL,YAT` at line 415082; `SElI:AP,AP90,CAE,CCS,LRV,MD,MW,MW72,PW,PWG,SKD,STC,VCP` at line 415257). The FRI hw2 build collapsed a comma-joined entry into one key. V1 class; the only comma-key ending `:FRI$` (`grep -c ',.*:FRI$'` = 1). No CORRECTIONS edit.

### V8 — 2 leading-space NMMB rows (lines 1–2): **SOURCE-CARRIED WHITESPACE — faithful pass-through; annotate**
- Rows: ` apPala:NMMB` (leading space), ` vinetf:NMMB` (line 1 of the file). Evidence: the whitespace is **verbatim in the NMMB source** — `csl-orig/v02/nmmb/nmmb.txt:1073` `…, apPala-puM,abAla-puM,…` and `:286` `<eid>68<syns> vinetf-puM,…`. ` vinetf` duplicates the clean 12-dict row `vinetf:AP,AP90,BEN,CAE,LRV,MW,MW72,SHS,STC,VCP,WIL,YAT` (hwnorm1-gen line 384780); ` apPala` has no clean twin (NMMB-only key). CORRECTIONS-gen has 0 leading-space rows.
- Verdict: known-bad formatting, faithful to source; upstream fix = whitespace strip in the NMMB build (`sanhw1.py` reading layer would also do); annotate; no edit here.

### Verdict summary

| # | Row/class | Count | Verdict | Fix owed |
|---|---|---|---|---|
| V1 | FRI-only non-SLP1 `<k1>` keys (incl. `Aptor..`, `cOs.`) | 928 FRI-only; 4 non-SLP1 keys (924 valid SLP1) | 4 known-bad, source-carried | upstream FRI `<k1>`/`<k2>` digitization / hw2 build (filed: FRI#29) |
| V2 | `???:IEG` | 1 | known-bad placeholder | upstream IEG build |
| V3 | `IV:FRI` | 1 | known-bad (V1, source-carried) | upstream FRI digitization |
| V4 | `durb˚:BEN` | 1 | source-convention, non-SLP1 | H9338/H9339 lane |
| V5 | `rASi_udaya:ABCH` | 1 | source-verbatim, non-SLP1 | H9338/H9339 lane |
| V6 | `savitf_pAripArSvaka:ABCH` | 1 | source-verbatim, non-SLP1 | H9338/H9339 lane |
| V7 | `SEla,SElI:FRI` | 1 | known-bad build artifact | upstream FRI hw2 build |
| V8 | 2 leading-space NMMB rows | 2 | source-carried whitespace | upstream NMMB build |

**Data fixes applied in this handoff: none** — every corrupted row lives only in hwnorm1-gen (CORRECTIONS-gen: 0 FRI, 0 dots, 0 `???`, 0 `˚`, 0 underscores, 0 leading-space rows), and the mission's edit scope is CORRECTIONS data + this note. Nothing was fixed, so nothing needed a source citation beyond the evidence above; nothing was dropped — all 8 units have verdicts.

## 5. Out of scope (not done, by mission scope)

- No hwnorm1 index/`hwnorm1c.txt` regeneration.
- No upstream filing of the V1/V2/V3/V7/V8 fixes (see §6 residuals).

## 6. Residuals (routed to GTD, dated 24-12-2026)

1. **@DO — FILED 26-12-2026:** [sanskrit-lexicon/FRI#29](https://github.com/sanskrit-lexicon/FRI/issues/29) — the FRI `<k1>` non-SLP1 key class (4 keys: `Aptor..` fri.txt:5443, `cOs.` :28936, `IV` :39235, `SEla,SElI` :40135; see §4 V1 / §8).
2. **@DO** — file upstream issue for NMMB leading-space keys (` apPala`, ` vinetf`) — one-line strip in the nmmb build.

## 7. Cross-family verification record (added 24-12-2026)

Independent cross-family verification (deepseek/deepseek-flash, PAID5 run 3, own fetches over raw.githubusercontent primaries, zero executor artifacts imported) **confirmed the core census exactly** — 470,843 / 431,510 / Δ39,333; 40,229 vs 896 keys; FRI greps 928 / 7,775 / 0; underscore=2, ring=1, leading-space=2; every cited source line — and returned **verdict FAIL with three defects in this note's first edition**, all corrected in the follow-up PR:

- (a) V1 wrongly reported `Aptor..`/`cOs.`/`IV` absent from upstream `fri.txt` (checked against a stale local clone; upstream carries them as `<k1>`/`<k2>` at lines 5443/28936/39235 — only `???` is source-absent);
- (b) §2b said "tail 14 more dicts" — actual 16 (27 codes);
- (c) §2a omitted 8 codes / 17 attributions (table sum 42,018 vs exact 42,035).

Verifier artifact: `VERIFY_deepseek_run3_24-12-2026.json` (referenced from the H9340 close record).

## 8. Correction record — v3, 26-12-2026 (V1 shape census)

_A live re-check after filing [sanskrit-lexicon/FRI#29](https://github.com/sanskrit-lexicon/FRI/issues/29) refuted the v2 V1 shape-census characterization (uppercase = OCR mis-map) and the "~738 garbage-shaped" count; this section records the correction. §1–§3, §4 V2–V8 and §7 are unaffected._

- **Recheck basis:** hwnorm1-gen `sanhw1/sanhw1.txt` @ `1a743c3` (470,843 rows) and `csl-orig/v02/fri/fri.txt` @ `6f6842f` (blob `01abad67b0cce3d6e7a22141cf3fce781b0c5262`, 47,478 lines, 8,155 `<k1>`/`<k2>` pairs, 7,775 distinct `<k1>` keys, 0 `<key>` elements).
- **Findings:**
  1. Of the 928 FRI-only keys, exactly **4** carry characters outside the SLP1 alphabet (`aAiIuUfFxXeEoOkKgGNcCjJYwWqQRtTdDnpPbBmyrlvSzshLMH`): `Aptor..` (fri.txt:5443), `cOs.` (:28936), `IV` (:39235), `SEla,SElI` (:40135). The same 4 are the only non-SLP1 keys among all 7,775 FRI-attributed rows; all 928 FRI-only keys exist as `<k1>` in fri.txt.
  2. The other **924** FRI-only keys consist only of SLP1 letters. Uppercase is normal SLP1 (aspirates, retroflexes, ś, long vowels): 409,519 of 470,843 corpus keys (87.0%) carry uppercase. 625 of the 629 uppercase-carrying FRI-only keys are all-SLP1-letter strings, and the v2 examples (`atiBrama`, `aDIte`, `aDomastaka`, `atisOhArda`) are regular SLP1 headwords whose IAST lines sit directly below them in fri.txt (`atibhrama` :811, `adhīte` :6136, `adhomastaka` :1315, `atisauhārda` :859).
  3. Therefore "629 carry uppercase letters (Russian/Czech OCR mis-maps)" and "~738 garbage-shaped" in the v2 V1 text are **retracted**; the actionable upstream defect class is the 4 non-SLP1 `<k1>` keys (V1 + V3 + V7), filed as [sanskrit-lexicon/FRI#29](https://github.com/sanskrit-lexicon/FRI/issues/29) on 26-12-2026.
- **Unchanged:** FRI-only total 928; FRI-attributed rows 7,775; delta/census numbers in §1–§3 and §4 V2–V8; #2837 previously closed `Aptor..` as print-faithful (two dots in print), noted in FRI#29 without re-litigating.

---
_Correction v3, 26-12-2026: DeepSeek V4.1 Flash (`opencode-go/deepseek-v4.1-flash`) — V1 shape census retracted per §8; upstream issue FRI#29 filed._

---
_By GLM (`glm-5.3-flash`) on the OxAlpha lane, 24-12-2026. Numbers regenerate from the one-liners in §2; re-verify against the live snapshots before quoting further._
