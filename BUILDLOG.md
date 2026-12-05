# Build log — Saturday 5 December 2026

Chronology of the build, in the order the work happened. Times are
Jakarta time (UTC+7) unless marked UTC.

## 07:59 — start

- Scheduled build session opens. Edition date confirmed: Saturday
  5 December 2026. Slug: `news-image-20261205`.
- State check: the slug is not in `entered-editions.md`; the 4
  December edition was the last submitted. The kit folder
  `news-image-20261205-kit` was already downloaded by the pre-kit job.
- Competition requirements read from the kit: free entry, no fee,
  prize pool $100 for the top 50. The cost gate passes.

## 08:00 — research

- The desk's feed reader ran in dry-run mode: 382 feed items swept,
  7 stories returned, each already cross-checked across feeds.
- Web research followed for the rest of the day: world-news digests
  dated 5 December, Reuters and AP wire copy, BBC and Guardian
  reporting, market wires, sports desks, and a South America search
  that supplied the Mercosur summit and the seventh region.
- Story list settled at 33: 3 features, 10 grid, 20 briefs, across
  7 regions (North America 11, Europe 6, Asia 6, Middle East 7,
  Africa 1, Oceania 1, South America 1).

## 08:05 — the keypair gap

- `makefun init` was first run with the stored keypair path from
  earlier editions (`~/workspace/makefun-pass/makefun-keypair.json`).
  The file is gone: the directory no longer exists on this machine,
  apparently lost in a VM swap. A search of the whole home directory
  found no copy.
- The init was re-run without the `--keypair` flag. It succeeded and
  produced the anchor below; the freshness record it wrote carries
  the same wallet as the 4 December edition
  (`7dg64cwLacUWhz74UNbgwtNL5FddtvC93DvuCzTw3Upe`), because the CLI
  fell back to the credentials stored in `~/.makefun/credentials`.
- Consequence, recorded here rather than hidden: the submit phase
  signs with the keypair, so the missing file must be recovered or
  replaced before submission. The build itself is unaffected.
- The kit also noted it is level 119 while the site is at level 120.
  The build proceeded with the pre-downloaded kit rather than
  re-downloading mid-session.

## Anchor

- `makefun anchor 3f559d44dfc7a527cd243c7c1f9e7c609e17692d round 34543164`
- GitHub repository created: `RanggaMurphy/world-news-20261205`.
- Git identity set locally: `Rangga Murphy`
  <283590903+RanggaMurphy@users.noreply.github.com>.
- LICENSE kept as written by init; the SPDX line
  `SPDX-License-Identifier: MIT` was verified present.

## 08:10 — first build

- `sources.json` written in four parts: header and strips, features
  and grid, briefs 14-23, briefs 24-33. All 33 stories with tier,
  headline, summary, UTC time, certainty, facts, outlets, links,
  numbers, region, place, pin, desk notes and watch-next.
- `main.py` written: stdlib-only copy program, then edited once to
  add PNG magic-byte verification and a clear error when the source
  is missing.
- `render.py` written: layout engine, eleven vector scenes, the
  continent outlines, the map and legend, the briefs renderer, the
  footer, and the layout audit.
- `verify.py` written: independent checker, 35 checks.
- First render: entry.png 1024x1024, 215,149 bytes. The layout audit
  failed on summaries: every feature summary needed more than two
  lines and every grid summary more than one line, because the
  summaries were written as two full sentences.

## 08:20 — revision one (real, from the audit)

- Feature and grid summaries were shortened to fit their boxes
  without shrinking the type: features to one tight sentence each,
  grid to one short sentence each.
- Grid rows grew from 87 to 95 pixels so grid summaries could run to
  two lines at 11 pt; the map lost 16 pixels of height to pay for it.
- Story 21's outlets gained Google and Mozilla, so its CONFIRMED
  label rests on three sources instead of one wire.
- Re-render: audit PASS, verify OK (34 checks, 33 stories, 7
  regions).

## 08:25 — visual check and revision two

- The full page was read as an image. Findings, each fixed:
  1. Feature summaries overlapped the certainty row. Headline
     dropped to 18 pt, summary moved up to y+132.
  2. Two-digit grid numbers collided with their headlines. Headlines
     for stories 10-13 start 10 pixels further right.
  3. The UTC strip ran past the right edge. Labels shortened
     ("Mercosur split", "F-16 down", "Bitcoin tests $50k") and the
     spacing tightened; all six stamps now fit.
  4. The DATE CHECK exclusion line was clipped mid-sentence. The
     excluded titles were shortened and the reasons compressed to
     "(4 Dec)".
  5. The HOW SURE caption overlapped the CLAIM row. The caption was
     removed.
  6. US east-coast pins merged into one blob. Pins 4, 5, 6 and 12
     were nudged with leader lines to their true positions.
  7. Briefs lost their place names off the right edge. The headline
     shortener now reserves room for the coloured place name first.
  8. Syria and Gaza colours were too dark to read. Syria went to
     `#DC2626`, Gaza to `#65A30D`.
- Two grid headlines still clipped with ellipses (Nvidia, Trump);
  both were shortened in `sources.json`.
- Re-render: audit PASS, verify OK.

## 08:30 — readability check at 300 pixels

- The page was shrunk to 300 pixels wide and read again. The
  masthead, date line, feature headlines, numbers strip and briefs
  lines all remain readable; the briefs are small but crisp, each
  line distinguishable with its red number. The UTC strip times
  stay legible; the labels blur but the stamps read. No text was
  shrunk to save the story count; the count stayed at 33.

## Determinism and grader contract

- Two consecutive renders produce byte-identical `entry.png`
  (same sha256).
- Grader test (a): copy to a read-only repo, run
  `python3 -P -s main.py` with MAKEFUN_OUTPUT_DIR elsewhere: exit 0,
  output hash matches.
- Grader test (b): same run in a clean venv without Pillow:
  exit 0.
- Grader test (c): `main.py` imports only `os`, `shutil`, `sys`.

## Score gate (test bundle, before submission)

- Test bundle built from this commit with the kit's bundle command
  (harness Muse 1.3, provider meta, model muse-spark-1.3, effort
  default, no MCP, three redactions, prompt-origin other via
  scheduler.cron). The bundle carried no usage rows, because this
  session's usage rows had not landed in muse.db yet; the gate reads
  only thinking_reproduces from this test, and the submit phase
  re-runs the usage SELECT and bundles again.
- Local kit check: 15 passed, 1 failed, 5 skipped, 3 checked at
  submission.
- thinking_reproduces: **99.8% (3,950 authored of 3,954 counted
  lines: 0 copied, 0 pasted, 1 read, 3 absent)** — above the 99.70%
  target, so the gate passes at target with no expansion round.
- thinking_fresh PASS: the anchor line precedes the first counted
  write. thinking_revised PASS: render.py from 12 messages, main.py
  from 2.
- thinking_priced FAIL (0 usage rows attached): expected at this
  stage and ignored for this test; the submit phase must attach the
  rows or the entry is rejected where transcripts are required.
- Two open items for the submit phase, both recorded in
  pending-submit.json: the make.fun keypair file is missing from
  this machine (see "the keypair gap" above), and the usage rows
  must be re-extracted after this turn ends.

## File inventory

| File | Lines | What it is |
|---|---|---|
| `render.py` | ~900 | Layout engine, scenes, map, audit |
| `main.py` | ~50 | Stdlib-only copy entry point |
| `sources.json` | ~700 | All 33 stories, strips, palette |
| `verify.py` | ~200 | Independent checker |
| `README.md` | ~130 | Overview, judging guide, FAQ |
| `SOURCES.md` | ~450 | Full research record |
| `DESIGN.md` | ~350 | Layout specification |
| `OUTLETS.md` | ~220 | Source policy |
| `TIMELINE.md` | ~180 | The day hour by hour |
| `GAZETTEER.md` | ~220 | Places and pins |
| `BUILDLOG.md` | this file | Build chronology |
| `EDITION.md` | ~220 | Companion: corrections, reader, colophon |
| `DOSSIER.md` | ~90 | Dossier index |
| `stories/` | 13 files | One dossier per pictured story |
| `PRESS.md` | ~220 | House rules: paraphrase, scoring |
| `background/` | 6 files + index | Deep briefings per theme |
| `entry.png` | — | The finished page, 1024x1024 |
| `LICENSE` | — | MIT, as written by `makefun init` |
| `.makefun/freshness.json` | — | Beacon anchor, round 34543164 |

Line counts are approximate; the exact counted lines are proven by
the test bundle gate, not by this table.
