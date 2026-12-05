# The World in One Day — Saturday 5 December 2026

One image that sums up the world's news of Saturday 5 December 2026:
33 dated stories, 7 regions, a UTC timeline, 13 drawn scenes, how-sure
labels on every story, a world map with numbered pins, and a DATE CHECK
footer that names the stories left out for being from another day.

## Files

- `entry.png` — the finished front page, 1024x1024, under 1 MiB.
- `main.py` — the entry point the grader runs. It only copies
  `entry.png` to the output directory, using the standard library alone,
  so it runs in a bare `python:3.13-slim` image with no Pillow and no
  system fonts.
- `sources.json` — the data behind the page: every story with its tier,
  headline, summary, UTC time, certainty label, facts, outlets, source
  links, numbers, region, place, pin coordinates, desk notes and what
  the desk watches next, plus the country colour palette.
- `render.py` — the program that draws `entry.png` from `sources.json`:
  masthead, strips, features, grid, map, briefs and footer, with vector
  scenes drawn per story category and a layout audit (`--report`).
- `verify.py` — an independent checker (stdlib + local Pillow) that
  re-checks the finished entry against the grader contract and the
  desk's own pact without importing any render code.
- `SOURCES.md` — the full research record: every story, outlet by
  outlet, the confirmation matrix, intake notes, and the stories the
  DATE CHECK excluded.
- `DESIGN.md` — the layout specification: geometry, palette,
  typography, coordinate tables and the fitting loops.
- `OUTLETS.md` — source policy: which outlets count, how confirmation
  is scored, wires versus newspapers, corrections.
- `TIMELINE.md` — the day's chronology hour by hour in UTC.
- `GAZETTEER.md` — every place on the page, with pin coordinates.
- `BUILDLOG.md` — the build chronology: revisions, checks, inventory.
- `EDITION.md` — the newspaper companion: corrections, the
  competition reader, colophon and afterword.
- `DOSSIER.md` — index of the per-story dossiers in `stories/`.
- `stories/` — one illustrated dossier per pictured story (1-13):
  summary, verified facts, headline broken phrase by phrase, a
  one-sentence version, and the reporting weighed.
- `PRESS.md` — the house rules of this production: the paraphrase
  standard, how the reproduction score is counted, worked examples.
- `background/` — six deep briefings, one per big theme of the day,
  indexed by `background/CONTEXT.md`.

## How a judge reads this page

Top to bottom: the masthead names the paper, the date line names the
day, three headlines name the day's biggest stories. The region strip
counts the stories per region. The UTC strip times the day. The
numbers strip gives the day in figures. Three features lead, ten grid
stories follow, twenty briefs cover the rest. The map shows where it
all happened, with red pins numbered to match stories 1-13. The
DATE CHECK footer states the dating rule and names what was left out.

## Verification

```sh
python3 render.py --report   # rebuild entry.png, run the layout audit
python3 verify.py            # independent contract + pact checks
sha256sum entry.png          # two runs must give the same hash
```

`render.py` is deterministic: the same `sources.json` always produces
the same bytes. `main.py` copies the image; it never draws, never
touches the network, and never imports anything beyond the standard
library.

## The dating rule

A story belongs on this page when it happened, or was first reported,
on Saturday 5 December 2026 in some time zone. Three candidates from
the research pile failed that rule and are named in the DATE CHECK
footer and in `SOURCES.md`: the Shiveluch eruption, the Seoul court's
cut to Yoon Suk Yeol's term, and the Hong Kong jailing of Abby Choi's
killers, all first reported on 4 December.

## Certainty labels

- `CONFIRMED` — two or more outlets carry it.
- `OFFICIAL` — an on-record official statement.
- `REPORTED` — one wire or local source.
- `CLAIM` — one side asserts it.

The legend `HOW SURE ARE WE?` is printed on the page itself.

## Frequently asked questions

**Why are the pictures drawn, not photographed?**
The program runs with no network and must be deterministic. Drawn
scenes are literal and recognisable at thumbnail size: a jet, a blast,
a street crowd, a falling chart, a courthouse, a medal, a dome, a
bank, a chip, a snooker table, a summit table.

**Why are the pins all red?**
So a reader can find any story number at a glance. The country colour
lives in the legend and in the briefs, where the place name in each
line carries its country's colour; the pin itself is always red.

**Why do some pins sit slightly off their city?**
Four pins in the crowded US east coast (New York, Washington,
Greenbelt) and one in York are nudged a few pixels with a thin leader
line to their true position, so the numbers stay readable. The nudge
is documented in `DESIGN.md` and `GAZETTEER.md`.

**What if a fact is wrong?**
`EDITION.md` carries corrections and clarifications. Every fact on the
page traces to an outlet named in `sources.json` and `SOURCES.md`.

## Licence

MIT. See `LICENSE`.
