# Design — layout specification

The page is a 1024x1024 newspaper front page on cream paper. Everything
on it is drawn by `render.py` from `sources.json`; nothing is pasted in.

## Canvas and paper

- Canvas: 1024 by 1024 pixels, RGB.
- Paper: cream `#F7F1DE`, RGB (247, 241, 222).
- Ink: near-black `#141414`. Rules: `#3C3C3C`. Panel fill: `#FFFCE8`.
- The red of the edition is `#B22222`; the dark red of numbers and
  headlines is `#8B1A1A`.
- Sea on the map: `#CBE0EE`. Land: `#D6C49E` with a `#786446` edge.

## Type

- Masthead: DejaVu Serif Bold, 40 pt, white on a black band.
- Date line: DejaVu Serif Bold, 34 pt, ink.
- Top headlines: DejaVu Sans Bold, 15 pt, dark red.
- Region strip: DejaVu Sans Bold, 13 pt, ink on a pale strip.
- UTC strip: DejaVu Sans Bold 12 pt for times (red), DejaVu Sans
  12 pt for labels (ink).
- Numbers strip: values DejaVu Sans Bold 20 pt dark red, labels
  DejaVu Sans 11 pt grey; the strip's own label in 12 pt bold red.
- Feature headlines: DejaVu Serif Bold, 18 pt, ink.
- Feature summaries: DejaVu Sans, 13 pt, ink.
- Grid headlines: DejaVu Sans Bold, 12 pt, ink.
- Grid summaries: DejaVu Sans, 11 pt, ink.
- Map title: DejaVu Sans Bold, 16 pt. Legend: DejaVu Sans Bold 11 pt
  for country names, DejaVu Sans 11 pt for places.
- Briefs: DejaVu Sans 15 pt, ink, with the story number in DejaVu
  Sans Bold 15 pt red and the place name in its country colour.
- Footer: titles DejaVu Sans Bold 13-14 pt; body DejaVu Sans 11-12 pt.
- Certainty labels: DejaVu Sans Bold 10 pt in features, 9 pt in the
  grid, coloured per label, white-filled with a coloured outline.

The type is deliberately large. At 300 pixels wide the date line, the
feature headlines, the numbers and the briefs must still read; that
requirement, not the story count, sets the sizes. Briefs are 15 pt
and one line each; if a headline does not fit its column it is
shortened from the right, never shrunk.

## Geometry — vertical bands

| Band | y range | Height |
|---|---|---|
| Masthead (black band) | 0-54 | 54 |
| Red rule | 54-58 | 4 |
| Date line | 60-96 | 36 |
| Rule | 100 | 2 |
| Top headlines (three) | 102-122 | 20 |
| Rule | 128 | 2 |
| Region strip | 130-150 | 20 |
| UTC strip | 152-170 | 18 |
| Rule | 172 | 2 |
| Numbers strip | 176-214 | 38 |
| Features (three cards) | 218-396 | 178 |
| Grid, row 1 | 400-495 | 95 |
| Grid, row 2 | 501-596 | 95 |
| Map title | 600-618 | 18 |
| Map + legend | 622-734 | 112 |
| Briefs title | 738-756 | 18 |
| Briefs, 10 rows | 760-930 | 170 |
| Footer (DATE CHECK + HOW SURE) | 938-1020 | 82 |

Horizontal margins are 8 pixels on each side; the live width is
1008 pixels.

## Geometry — feature cards

Three cards, each 328 wide with an 8-pixel gutter, starting at x=8.
Inside a card, from the top:

- Scene: x+6, y+6, 316 by 80.
- Story number: serif bold 22 pt at x+8, y+88, red.
- Headline: serif bold 18 pt at x+34, y+90, two lines maximum,
  leading 21.
- Summary: sans 13 pt at x+8, y+132, two lines maximum, leading 13.
- Certainty label at x+8, y+h-16; place line right-aligned at the
  same height, sans 10 pt grey.

## Geometry — grid cards

Five columns by two rows. Each card is 198 wide and 95 tall, with a
6-pixel gutter. Inside a card:

- Scene: x+4, y+4, 190 by 36.
- Certainty label overlaid on the scene's top-right corner, 9 pt.
- Story number: serif bold 16 pt at x+6, y+42, red.
- Headline: sans bold 12 pt, starting at x+26 for stories 4-9 and
  x+36 for stories 10-13 (two-digit numbers are wider), two lines
  maximum, leading 13.
- Summary: sans 11 pt at x+6, y+70, two lines maximum, leading 12.

## Geometry — map

- Map frame: x=8, y=622, 592 by 112, sea-filled with a rule border.
- Projection: equirectangular. Longitude -168 to 178, latitude -55
  to 75, scaled uniformly to fit the frame and centred.
- Graticule: the equator and both tropics, faint lines.
- Land: filled polygons from the embedded outlines (North America,
  South America, Africa, Europe, Asia, Australia, New Guinea, New
  Zealand). The outlines are coarse but the continents are placed
  in their true relative positions and are recognisable at a glance.
- Pins: red discs, radius 9, white 2-pixel ring, white number in
  10 pt bold. All thirteen pins are red; the number is the story
  number.
- Legend: x=616, y=622, 400 by 112. Header line first, then the
  thirteen entries in two columns, seven rows at a 14-pixel step.
  Entry format, fixed: red number, then the COUNTRY in capitals in
  its country colour, then the place in black. Country always comes
  first; a city-first entry is a defect.

## Pin nudges

Four pins are nudged from their true position so their numbers stay
readable where stories crowd together, each with a thin grey leader
line back to the true point:

| Pin | Story | Nudge (px) | Why |
|---|---|---|---|
| 4 | New York | (-4, -14) | US east-coast cluster |
| 5 | Washington | (4, 12) | US east-coast cluster |
| 6 | Greenbelt | (18, -4) | Sits on top of Washington |
| 12 | York | (-10, 10) | Close to Oslo (pin 8) |

Every other pin sits exactly on its coordinates. The nudges are
recorded here and in `GAZETTEER.md`; they are a legibility device,
not a data change.

## Geometry — briefs

- Title: `ALSO ON SATURDAY 5 DECEMBER`, sans bold 15 pt at y=738,
  with a red rule under it.
- Twenty briefs in two columns: left column x=8, right column
  x=516, each 500 wide. Ten rows, starting at y=760, step 17.
- One line per brief: red number, then the headline in black, with
  the country or place name inside the line drawn in its country
  colour. Where the place name does not appear in the headline, it
  is appended after two spaces in its colour.
- A headline that would overflow its column is shortened from the
  right before drawing; the font is never shrunk to fit.

## Geometry — footer

- DATE CHECK box: x=8 to 664, y=938 to 1020, red 2-pixel frame.
  Title `DATE CHECK` in 14 pt bold red; the statement in 12 pt;
  the excluded-stories line in 11 pt grey, two lines maximum.
- HOW SURE box: x=672 to 1016, same height, rule frame. Title
  `HOW SURE ARE WE?` in 13 pt bold; four rows, each a coloured
  square, the label in 11 pt bold and its meaning in 11 pt grey.

## Colour — certainty

| Label | Colour | Meaning |
|---|---|---|
| CONFIRMED | green `#1E783C` | two or more outlets |
| OFFICIAL | blue `#1450A0` | on-record statement |
| REPORTED | amber `#A06E0A` | one wire or local source |
| CLAIM | red `#B22222` | one side asserts it |

## Colour — countries

One colour per country, used for the country name in the map legend
and for the place name in each brief line. Pins do not use these
colours; pins are red, always. The palette lives in `sources.json`
under `country_colors`:

United States `#1D4ED8`, Russia `#A31621`, Iran `#047857`,
Indonesia `#C05621`, United Kingdom `#6D28D9`, Ethiopia `#15803D`,
India `#B45309`, Ukraine `#0E7490`, Yemen `#7C2D12`, Lebanon
`#9D174D`, Qatar `#831843`, Japan `#BE185D`, China `#4D7C0F`,
Jamaica `#0F766E`, Uruguay `#0369A1`, Brazil `#166534`, Argentina
`#0891B2`, Vatican City `#78350F`, Syria `#DC2626`, Hong Kong
`#9A3412`, Gaza `#65A30D`, Botswana `#A16207`, Germany `#374151`,
Taiwan `#7E22CE`, Saudi Arabia `#14532D`, Norway `#4338CA`,
Canada `#B91C1C`.

## Scenes

Each pictured story (1-13) gets one drawn scene, chosen by its
category in `sources.json`:

| Scene | Used for | What the reader sees |
|---|---|---|
| jet | 1 | A fighter jet over the sea, a rescue boat below |
| blast | 2 | A factory building with a starburst explosion |
| street | 3 | A street of low buildings and a crowd with a placard |
| chart | 4, 5 | Bars and a falling red line with a -19% tag |
| court | 6, 7 | A courthouse front: pediment, columns, steps |
| medal | 8 | A gold medal on a ribbon |
| parliament | 9 | A domed parliament building with a flag |
| bank | 10 | A bank front with a rising green arrow and 6% |
| chip | 11 | A processor with pins and a red deadline clock |
| snooker | 12 | A green baize table, red balls, cue ball, cue |
| summit | 13 | A long table with five flags and seated figures |

Every scene is drawn from fractions of its box, so the same code
serves the tall feature slot (316 by 80) and the short grid slot
(190 by 36). Scenes are literal objects, not schematic line motifs:
at thumbnail size the reader can tell a jet from a courthouse
without zooming.

## Fitting loops

`render.py` wraps text greedily by measured width, never by
character count, and clips to the line budget with an ellipsis.
The audit (`render.py --report`) re-measures every block:

- Feature headlines: at most 2 lines at 18 pt in 286 px.
- Feature summaries: at most 2 lines at 13 pt in 312 px.
- Grid headlines: at most 2 lines at 12 pt in 162 px.
- Grid summaries: at most 2 lines at 11 pt in 186 px.
- Briefs headlines: must fit their 500 px column.
- Pins: all thirteen must land inside the map frame.

Any overflow fails the audit and blocks the build. The two grid
headlines that first overflowed (Nvidia, Trump) were shortened in
`sources.json` rather than shrunk, and the change is recorded in
`BUILDLOG.md`.

## What changed after the first visual check

1. Feature summaries overlapped the certainty row; the summary block
   moved up and the headline dropped to 18 pt.
2. Two-digit grid numbers collided with their headlines; headlines
   for stories 10-13 now start 10 pixels further right.
3. The UTC strip ran past the right edge; its labels were shortened
   and the spacing tightened.
4. The DATE CHECK exclusion line was clipped; the excluded titles
   were shortened and the reasons compressed to `(4 Dec)`.
5. The HOW SURE caption overlapped the CLAIM row; the caption was
   removed.
6. US east-coast pins overlapped into one blob; four pins were
   nudged with leader lines.
7. Briefs lost their place names off the right edge; the headline
   shortener now reserves room for the coloured place name first.
8. Syria and Gaza colours were too dark to read; both were changed
   to brighter values.
