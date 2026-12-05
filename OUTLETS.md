# Outlets — source policy

## Which outlets count

The desk trusts, in order: the wires (Associated Press, Reuters,
Agence France-Presse), the public broadcasters and newspapers of
record (BBC, the Guardian, NPR), the specialist desks (DW, the
Financial Times, the Wall Street Journal, The Block for crypto
markets), and official sources speaking on the record (the Bureau of
Labor Statistics, the Reserve Bank of India, Google and Mozilla
announcing their own decisions, TSMC announcing its own investment).

Morning digests (Jagran Josh, Studmentor, Newsmriti, SimpleLife
News, Crypto Economics News, Briefly, DNTWOK, Focal News, CricAi,
Devdiscourse, Traders Union) count as outlets for briefs, but a brief
that rests on a digest alone is labelled REPORTED, never CONFIRMED.
A digest that names its own sources (for example, a digest page that
lists five outlets behind a headline) is treated as a pointer to
those outlets, not as a sixth outlet.

## How confirmation is scored

- `CONFIRMED` — two or more independent outlets carry the same core
  facts. The outlets must be independent: two digests that both
  reprint the same wire count as one.
- `OFFICIAL` — the fact comes from an on-record official statement
  or release: a court ruling, a central-bank decision, a labour
  statistics release, a company's own announcement. One official
  source is enough, because the source is the actor itself.
- `REPORTED` — one wire or one local source. The fact is carried,
  but the desk has not seen a second outlet confirm it.
- `CLAIM` — one side asserts something contested, and no other side
  has confirmed it. No story on this page is a CLAIM; the label
  exists in the legend so the reader knows what it would mean.

## Wires versus newspapers

A wire (AP, Reuters, AFP) is a primary carrier: it reports what its
own correspondents saw or were told, and other outlets reprint it.
A newspaper that reprints a wire adds no confirmation of its own.
The confirmation matrix in `SOURCES.md` therefore counts a wire and
its reprints as one column. Two wires, or a wire plus a newspaper
with its own reporting, count as two.

## What does not count

- Social-media posts, unless they are the event itself (none are on
  this page).
- Aggregators that do not name their sources.
- A single digest that lists the same headline twice.
- The desk's own earlier editions.
- Anonymous claims carried by one outlet with no corroboration:
  those stay out, or enter as CLAIM with the claimant named.

## Corrections

When an outlet corrects a story after the page closes, the correction
goes in `EDITION.md` under "Corrections and clarifications", with the
date the correction was published. The page itself is never silently
altered after submission; the printed image is the record of what the
desk knew at build time.

The desk's standing corrections policy:

1. A wrong number is corrected with the right number and the source
   of the correction.
2. A wrong name is corrected with the right spelling and an apology
   in one line.
3. A story that turns out to have been dated to the wrong day is
   struck from the edition's record and named in the next edition's
   DATE CHECK.
4. A correction never changes the story count retroactively; it is
   recorded alongside the original.

## Outlet notes for this edition

- **Associated Press** — carried the F-16 crash, the Sarov blast, the
  Papua toll, the Fort Hood ruling, the Nobel decision, the Abiy
  change and the Nvidia filing story. The desk's most-used wire
  today.
- **Reuters** — carried the Sarov blast, the jobs report, the Fort
  Hood ruling, the Abiy change, the P-256 decision, the TSMC pledge,
  the ICE shooting and the Huang transcript. The second wire.
- **BBC** — carried Sarov, Fort Hood, Abiy, Nvidia and the snooker
  result. Its sport desk supplied the day's completed result.
- **The Guardian** — carried the F-16 crash, Sarov and Nvidia.
- **DW** — carried the F-16 crash and the Sarov explainer; the
  explainer is what let the desk say the blast was not comparable
  to Chernobyl.
- **NPR** — carried the Nobel committee decision.
- **Wall Street Journal** — first reported the F-16 crash and
  carried the market slide and the jobs reaction.
- **The Block / TradingView** — supplied the Bitcoin low and the
  liquidation figure.
- **Dow Jones / Morningstar** — carried the jobs headlines at the
  5 PM ET close.
- **Bureau of Labor Statistics** — the official source for the jobs
  numbers.
- **Reserve Bank of India** — the official source for the rate hike.
- **Al Jazeera** — carried the F-16 crash, the Papua toll, the
  Houthis' third night and the Lebanon blast.
- **Financial Times** — carried the Mercosur split, via the
  Traders Union and Devdiscourse write-ups.
- **AFP / Politico** — carried the Bolton sentence alongside AP.
- **SimpleLife News** — the digest that supplied most of the briefs;
  every brief from it is labelled REPORTED.
- **Jagran Josh / Studmentor / Newsmriti** — the Indian morning
  digests that supplied the RBI hike, the Kyiv strikes, the Gaza
  rains and the Kuno cubs.

## Outlet counts

Outlets named across the edition: 31 distinct names. Wires: 3.
Newspapers and broadcasters of record: 6. Official sources: 5.
Specialist desks: 5. Digests: 12. The full list per story is in
`sources.json` under `outlets` and in the matrix in `SOURCES.md`.
