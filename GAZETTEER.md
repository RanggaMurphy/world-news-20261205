# Gazetteer — places on the page

Every place named on the front page, with its pin where the story is
pictured, its region, and what happened there. Coordinates are
latitude, longitude in decimal degrees. Pins are numbered 1-13 for
the pictured stories; briefs name their places in the briefs list
without a pin.

## Pinned places (stories 1-13)

| Pin | Place | Country | Lat, Lon | Region | Story |
|-----|-------|---------|----------|--------|-------|
| 1 | Strait of Hormuz | Iran | 26.50, 56.30 | Middle East | Jet down; pilot rescued by a drone boat |
| 2 | Sarov | Russia | 54.93, 43.32 | Europe | Blast at the nuclear weapons centre |
| 3 | Jayapura | Indonesia | -2.53, 140.72 | Oceania | Papua unrest; police toll 62 |
| 4 | New York | United States | 40.71, -74.01 | North America | Bitcoin slides under $50,000 |
| 5 | Washington | United States | 38.91, -77.04 | North America | US jobs stall; payrolls -6,000 |
| 6 | Greenbelt, Maryland | United States | 39.00, -76.92 | North America | Bolton sentenced to six months |
| 7 | Fort Hood, Texas | United States | 31.13, -97.78 | North America | Execution of Nidal Hasan goes ahead |
| 8 | Oslo | Norway | 59.91, 10.75 | Europe | Nobel Peace panel chief denied a term |
| 9 | Addis Ababa | Ethiopia | 9.01, 38.75 | Africa | Abiy moves to the presidency |
| 10 | Mumbai | India | 19.08, 72.88 | Asia | Central bank lifts the rate to 6% |
| 11 | Santa Clara | United States | 37.35, -121.95 | North America | Nvidia misses its filing deadline |
| 12 | York | United Kingdom | 53.96, -1.08 | Europe | Trump beats O'Sullivan 6-4 |
| 13 | Montevideo | Uruguay | -34.90, -56.16 | South America | Mercosur split widens |

## Pin nudges

Pins 4, 5, 6 and 12 are nudged a few pixels from their true
positions, each with a thin grey leader line back to the true point,
because their stories crowd together on a 592-by-112 map:

- Pin 4 (New York): nudged 4 left, 14 up. New York, Washington and
  Greenbelt sit within about three degrees of each other; un-nudged
  they merge into one red blob.
- Pin 5 (Washington): nudged 4 right, 12 down.
- Pin 6 (Greenbelt): nudged 18 right, 4 up. Greenbelt sits almost on
  top of Washington; without the nudge its number is unreadable.
- Pin 12 (York): nudged 10 left, 10 down. York and Oslo (pin 8) sit
  twelve degrees apart in longitude; their discs touch without it.

No other pin is nudged. The nudges are a legibility device, and the
true coordinates above are the record.

## Brief places (stories 14-33, no pin)

| Story | Place | Country | Region | What happened there |
|---|---|---|---|---|
| 14 | Kyiv | Ukraine | Europe | Strikes kill 25; German embassy damaged |
| 15 | Riyadh | Saudi Arabia | Middle East | Houthis target the city a third night |
| 16 | Beirut | Lebanon | Middle East | Grenade blast wounds three soldiers |
| 17 | Doha | Qatar | Middle East | Vance coordinates Iran outreach |
| 18 | Tehran | Iran | Middle East | President says Iran is open to talks |
| 19 | Okinawa | Japan | Asia | US troops face new off-base rules |
| 20 | London | United Kingdom | Europe | King and tech chiefs set AI principles |
| 21 | Mountain View | United States | North America | Google moves off the P-256 standard |
| 22 | San Francisco | United States | North America | AI labs found open to cyber theft |
| 23 | Phoenix, Arizona | United States | North America | TSMC pledges $100bn more |
| 24 | Shanghai | China | Asia | Tesla driver aid launches |
| 25 | San Antonio, Texas | United States | North America | ICE agent shoots a man |
| 26 | Washington | United States | North America | Huang testimony published |
| 27 | Washington | United States | North America | Billie Holiday pardoned |
| 28 | Vatican City | Vatican City | Europe | Two patriarchs removed |
| 29 | Damascus | Syria | Middle East | Assad-era debts refused |
| 30 | Beijing | China | Asia | US researcher jailed |
| 31 | Hong Kong | Hong Kong | Asia | Joshua Wong appeals |
| 32 | Gaza City | Gaza | Middle East | Rain floods displacement camps |
| 33 | Kuno National Park, India | Botswana | Asia | Cheetah gives birth to four cubs |

Note on story 33: the place is Kuno National Park in India, but the
country colour is Botswana's, because the cheetah came from
Botswana and the story's country field records the animal's origin.
The legend and the briefs both follow the `country` field, so the
page is consistent with its own data; the dossier for story 33
records the distinction.

## Places named in the UTC strip and numbers strip

- Montevideo (00:09), the Strait of Hormuz (00:48), Greenbelt
  (05:19), Washington (13:30), New York (16:41, markets), Wall
  Street (22:15).
- Papua, Sarov, the United States, the Bitcoin market, India: the
  numbers strip's six figures belong to Jayapura, Sarov, Washington,
  Washington, the global crypto market, and Mumbai.

## Places named in the DATE CHECK footer

- Kamchatka (Shiveluch eruption, excluded, first reported 4 Dec).
- Seoul (Yoon term cut, excluded, first reported 4 Dec).
- Hong Kong (Abby Choi killers jailed, excluded, first reported
  4 Dec).

## How to read the map

The map is an equirectangular projection: longitude runs straight
across, latitude straight down, so shapes near the poles stretch
and the far north looks wider than it is. The continents are drawn
from coarse outlines; small islands and the far north are simplified
away. What matters is that a reader can find the Americas on the
left, Africa and Europe in the middle, Asia on the right, and
Australia at the lower right, and that every red pin sits on the
country its story belongs to. The graticule lines (equator and both
tropics) are the reader's guide to latitude.
