# Changelog

## 2026-12-04 — Align with arXiv:2612.05701 (v1.152)

- Synchronized companion metadata (`metadata.json`, `CITATION.cff`, `citation.bib`, `NOTICE`, and README headers/badges) with the published arXiv preprint **arXiv:2612.05701** (`v1.152`, 2026-12-04) and its 57-author list.
- Added a **News** section and inline **Citation** (BibTeX block) to both English and Simplified Chinese README files.
- Aligned the README six-level table wording (`Scripted`, `Specialist`, `Generalist`, `Self-Practice`, `Lifelong Intelligence`, `Embodied AGI`) and CSV documentation with the published paper, and updated the `Era0` source link in `data/systems.csv` and `data/breadth_triples.csv` with a fresh `levels_matrix` build.
- Expanded the README bibliography list from 214 works to **255 works** (253 papers and 2 books), achieving 100% coverage of all **266 cited references** in `v1.152` (48 added papers, 7 obsolete entries removed, 11 non-paper sources recorded in `excluded`, and 14 venue/URL upgrades).

## 2026-11-17 — Expand the manuscript reading list

- Expanded the inline README collection from 30 works to 212 papers and two
  books, organized under twelve technical headings. Included every scholarly
  work cited by the current English manuscript; excluded nine non-paper or
  duplicate source entries from the paper count.
- Added source-backed official artifact links for widely used robot policies,
  datasets and evaluation tools. Kept the paper's thesis, illustration and
  visible six-level framework at the front of both README files.
- Added a reusable citation extractor and citation-coverage validation. This
  imports bibliography metadata without inventing new technical summaries or
  changing manuscript content and LoEI annotations.

## 2026-11-17 — Restore the paper's main narrative

- Restored the thesis, illustration and unfolded six-level framework at the
  beginning of both README files. The simple inline paper list follows them.

## 2026-11-17 — Single README paper list

- Moved all paper entries into the bilingual README under ten technical headings.
- Removed separate catalogue pages, level-led Markdown inventories and public
  link-status tables. Each work now uses a title, publication details and resource links.
- Simplified contributor instructions and forms. Source data and scientific
  evidence remain intact.

## 2026-11-17 — Technical paper and artifact catalogue

- Made technical categories the primary README and paper-list navigation, with
  ten topic pages and a structured initial collection of 30 previously covered
  works. Preserved the 102-row LoEI inventory separately as `SYSTEMS.md`.
- Verified separate official Paper, Code, Project, Data and Model destinations,
  recording source chains, check dates and explicit availability states.
  Qualified shared, versioned and partial artifacts in the displayed links.
- Added catalogue generation, count badges, integrity checks and contributor
  instructions. Catalogue edits do not assign new LoEI levels or change audit
  verdicts, and generation does not refresh links or dates automatically.

## 2026-11-17 — Companion repository preparation

- Reorganized the bilingual README around the six-level framework, technical
  reading routes, data and community contributions; added local generated badges
  and the current manuscript illustration.
- Added a ten-direction technical reading map, data guide and maintainer workflow.
- Added contribution guidance, resource/correction/placement issue forms and a PR
  template, plus manuscript citation metadata and scoped license notices.
- Replaced hard-coded README snapshots with checked templates and manuscript
  metadata. Counts now reflect the existing selected audit: 23 candidate and 1
  fail decisions across 24 claims; no scientific verdict was changed in this work.
- Added no-write generation checks, CSV-aware validation and manual artifact-only
  literature discovery. This preparation is separate from a public launch.

## 2026-10-10 (v0.4)

- Added embodied **Affordance Learning** to the taxonomy: new survey chapter (perception / reasoning / action interface), 7 systems in the matrix (SayCan, VoxPoser, ReKep at L2-narrow; Where2Act, VRB, RT-Affordance, AFUN as components), and an `Affordance Learning` bucket in the weekly digest classifier.
- Matrix now covers 57 systems; Fig.1 regenerated.

## 2026-10-10 (v0.3)

- Fig.1 redesigned as a chip-roadmap graphic in the Roban palette (wine/slate/taupe on warm paper); no scatter, no leader lines; deterministic builds with a geometry self-audit.
- Bilingual README (English default + 简体中文).
- CI: `validate.sh` runs on every PR; weekly digest automated; figure freshness enforced by a sha256 manifest.
- Fig.1a-style survey coverage in the technical report: RSI (three nested loops), memory taxonomy, in-context learning, harnesses, P1–P5 measurement protocols.

## 2026-10-10 (v0.2)

- Levels matrix expanded to 50 systems; all arXiv ids verified against local database.
- Fig.1 released: `figures/levels_matrix.{png,pdf}` with anti-overlap label stacking and geometry self-check (`scripts/make_levels_matrix.py`).

## 2026-10-10 (v0.1)

- Initial scaffold: L0–L5 levels table, survey taxonomy, levels matrix seeded with 21 systems, weekly arXiv digest automation, contribution guidelines.
- First weekly digest archived (`data/digests/20261010.md`, 60 papers).
