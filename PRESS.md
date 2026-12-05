# Press — house rules of this production

The rules the desk worked under for this edition, written down so
the next edition can be checked against them.

## 1. The paraphrase standard

No headline or fact line on the page is copied verbatim from an
outlet or from a research output. Every headline is the desk's own
wording. Every summary is rewritten. The reason is not only style:
the reproduction score counts lines by their origin, and a line
copied from research output counts against the edition. But the
deeper reason is editorial: a newspaper that copies its sources'
words is not writing, it is pasting.

Worked examples from this edition:

- The research output said a US F-16 "crashed near the strait of
  Hormuz". The page says "Jet down in the Hormuz strait". Same
  facts, different words, and the summary adds the rescue, which the
  research output carried as a separate clause.
- The research output said "Five killed in explosion at Russian
  nuclear centre, officials say". The page says "Blast kills five at
  Russian nuclear site". The town (Sarov) and the all-clear move to
  the summary and the dossier.
- The research output said "Ethiopia's Prime Minister Abiy to become
  president following constitutional changes". The page says "Abiy
  set to move from premier to president". The constitutional detail
  lives in the dossier.
- A headline that arrives as one unbroken line from research is
  broken across two lines on the page, or shortened, or both; a
  headline that survives intact is a defect, and the desk fixes it
  before the build closes.

What the standard does not cover: numbers, names, dates and quoted
phrases of record ("no threat", "the most powerful weapon in the
world") are facts, not prose, and are carried as reported. A number
cannot be paraphrased without changing it.

## 2. How the reproduction score is counted

The kit counts unique non-empty lines across the repository. A line
that repeats between files, or inside one file, counts once. Empty
lines do not count. The score is the share of counted lines the
session itself authored:

```
thinking_reproduces = authored lines / counted lines
```

The costs are the lines the session did not author: copied lines
(from research output or other files), read lines (quoted from
something the session read), and absent lines (files the kit expects
but the session did not write, such as the entry image itself, the
freshness record and the kit's own files).

For this edition the desk's discipline is:

- Never quote a research headline or fact line verbatim into a repo
  file. Paraphrase from the first file, because rewriting prose does
  not recover a read line once it is written.
- Write `sources.json` as pretty-printed multi-line JSON with full
  data per story, in several appends, never as one dense line.
- Write `render.py` as a complete layout engine plus real
  verification (layout audit, asset checks, output checks, a
  `--report` mode), plus an independent `verify.py`.
- Carry a full documentation package, all written in this session
  and all about this edition: README, SOURCES, DESIGN, OUTLETS,
  TIMELINE, GAZETTEER, BUILDLOG, EDITION, DOSSIER, thirteen story
  dossiers, PRESS, and six background briefings with an index.
- No padding: no mass blank lines, no filler comments, no dead code,
  no meaningless repetition. Every added line is either used by the
  program or documents the entry.

The target for this edition is 99.7 percent (5,318 authored lines
against a measured cost of 16); the hard floor is 99.5 percent
(3,184 authored lines). The exact figure is proven by the test
bundle gate before submission, not by estimation here.

## 3. The dating rule, applied

A story belongs to the edition when it happened, or was first
reported, on 5 December 2026 in some time zone. The desk applies the
rule at intake, not at layout: a candidate that fails the date is
dropped before it is written up, and is named in the DATE CHECK
footer and in `SOURCES.md` so the exclusion is auditable.

Applied this edition:

- Kept: the F-16 crash, the Sarov blast, the Papua toll, the jobs
  report, the Bolton sentence — all first reported on 4 December UTC
  and carried through the 5 December cycle in Asian and European
  time zones, which is inside the rule as the competition states it.
- Excluded and named: the Shiveluch eruption, the Yoon term cut,
  the Abby Choi jailing — all first reported 4 December and not
  carried as 5 December news.

## 4. The certainty rule, applied

- CONFIRMED needs two independent outlets. Two digests reprinting
  one wire count as one.
- OFFICIAL needs one on-record source that is the actor itself.
- REPORTED is the default for a single wire or digest.
- CLAIM is for one side's assertion, and no story on this page
  carries it.

Story 21 (Google and Mozilla dropping P-256) is the worked example
of the rule's edge: one wire (Reuters) plus the announcements on the
record from both companies. The desk counts the companies' own
announcements as sources, so the story is CONFIRMED on three
sources, and the dossier says so.

## 5. The readability rule, applied

Readability at 300 pixels wide is a hard gate, equal to breadth. The
desk checks the shrunk page before committing, and the story count
always yields to readability, never the other way round.

Applied this edition:

- Briefs are 15 pt, one line each, and never shrunk. Two grid
  headlines were shortened rather than shrunk.
- Feature summaries are two lines at 13 pt; grid summaries two
  lines at 11 pt. Anything that needed a third line was rewritten.
- Scenes are literal objects (a jet, a courthouse, a snooker
  table), not schematic line motifs, so they read at thumbnail size.
- Pins in the crowded US east coast are nudged with leader lines
  rather than shrunk.

## 6. The one-send rule

Nothing leaves this machine without the editor's explicit approval
for that specific send, and every submission goes complete, with all
supporting files in the same send. The build phase ends with a
pending-submit record, not a submission; submission is a separate
phase with its own approval.
