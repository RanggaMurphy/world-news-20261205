"""Independent checker for the finished entry (stdlib + local Pillow).

Re-checks the built entry.png and sources.json against the grader
contract and the desk's own pact, without importing any render code:
image format, size and dimensions; story counts and tiers; pin
coordinates inside the map frame; certainty labels; country colours;
the DATE CHECK footer naming excluded stories; and the main.py import
list (stdlib only). Exit 0 when every check passes.

Usage: python3 verify.py
"""

import ast
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PNG = os.path.join(HERE, "entry.png")
SOURCES = os.path.join(HERE, "sources.json")
MAIN = os.path.join(HERE, "main.py")

MAX_BYTES = 1048576
MAX_DIM = 1024
MAP_BOX = (8, 622, 592, 112)
LON_MIN, LON_MAX = -168.0, 178.0
LAT_MIN, LAT_MAX = -55.0, 75.0
CERTAINTIES = {"CONFIRMED", "OFFICIAL", "REPORTED", "CLAIM"}
REGIONS = {"North America", "Europe", "Asia", "Middle East", "Africa",
           "Oceania", "South America"}
STDLIB = {"os", "shutil", "sys"}

failures = []
notes = []


def check(name, ok, detail=""):
    mark = "PASS" if ok else "FAIL"
    print("[%s] %s %s" % (mark, name, detail))
    if not ok:
        failures.append(name)


def project(lon, lat):
    box = MAP_BOX
    scale = min(box[2] / (LON_MAX - LON_MIN), box[3] / (LAT_MAX - LAT_MIN))
    mw = (LON_MAX - LON_MIN) * scale
    mh = (LAT_MAX - LAT_MIN) * scale
    ox = box[0] + (box[2] - mw) / 2
    oy = box[1] + (box[3] - mh) / 2
    return (ox + (lon - LON_MIN) * scale, oy + (LAT_MAX - lat) * scale)


def main():
    from PIL import Image

    # --- image contract -------------------------------------------------
    check("entry.png exists", os.path.isfile(PNG))
    if not os.path.isfile(PNG):
        print("cannot continue without entry.png")
        return 1
    size = os.path.getsize(PNG)
    check("entry.png under 1 MiB", size <= MAX_BYTES, "(%d bytes)" % size)
    with open(PNG, "rb") as fh:
        magic = fh.read(8)
    check("PNG magic bytes", magic == b"\x89PNG\r\n\x1a\n")
    img = Image.open(PNG)
    check("image is 1024x1024", img.size == (MAX_DIM, MAX_DIM),
          "(%dx%d)" % img.size)
    check("image mode is RGB", img.mode == "RGB", "(%s)" % img.mode)

    # --- sources contract ----------------------------------------------
    with open(SOURCES, encoding="utf-8") as fh:
        data = json.load(fh)
    stories = data["stories"]
    check("story total is 29 or more", len(stories) >= 29,
          "(%d stories)" % len(stories))
    tiers = {}
    for st in stories:
        tiers[st["tier"]] = tiers.get(st["tier"], 0) + 1
    check("three features", tiers.get("feature", 0) == 3,
          "(%d)" % tiers.get("feature", 0))
    check("ten grid items", tiers.get("grid", 0) == 10,
          "(%d)" % tiers.get("grid", 0))
    check("sixteen or more briefs", tiers.get("brief", 0) >= 16,
          "(%d)" % tiers.get("brief", 0))
    numbers = sorted(st["n"] for st in stories)
    check("stories numbered 1..N without gaps",
          numbers == list(range(1, len(stories) + 1)),
          "(%s)" % (numbers[:3] + ["..."] + numbers[-2:]))
    regions = {st["region"] for st in stories}
    check("regions are named regions", regions <= REGIONS, "(%s)" % regions)
    check("seven regions present", len(regions) == 7,
          "(%d: %s)" % (len(regions), sorted(regions)))

    # --- per-story fields ------------------------------------------------
    bad_cert = [st["n"] for st in stories
                if st["certainty"] not in CERTAINTIES]
    check("every story has a valid certainty label", not bad_cert,
          "(bad: %s)" % bad_cert)
    bad_region = [st["n"] for st in stories if not st["region"]]
    check("every story has a region", not bad_region)
    no_summary = [st["n"] for st in stories if not st.get("summary")]
    check("every story has a summary", not no_summary)
    no_outlets = [st["n"] for st in stories if len(st.get("outlets", [])) < 1]
    check("every story names at least one outlet", not no_outlets,
          "(missing: %s)" % no_outlets)
    confirmed = [st["n"] for st in stories
                 if st["certainty"] == "CONFIRMED"
                 and len(st.get("outlets", [])) < 2]
    check("CONFIRMED stories name 2+ outlets", not confirmed,
          "(short: %s)" % confirmed)
    no_facts = [st["n"] for st in stories if not st.get("facts")]
    check("every story lists verified facts", not no_facts)
    no_watch = [st["n"] for st in stories if not st.get("watch_next")]
    check("every story names what the desk watches next", not no_watch)
    no_desk = [st["n"] for st in stories if not st.get("desk_notes")]
    check("every story carries desk notes", not no_desk)

    # --- pins ------------------------------------------------------------
    pictured = [st for st in stories if st["tier"] in ("feature", "grid")]
    check("thirteen pictured stories", len(pictured) == 13,
          "(%d)" % len(pictured))
    out_of_map = []
    for st in pictured:
        px, py = project(st["lon"], st["lat"])
        if not (MAP_BOX[0] <= px <= MAP_BOX[0] + MAP_BOX[2]
                and MAP_BOX[1] <= py <= MAP_BOX[1] + MAP_BOX[3]):
            out_of_map.append(st["n"])
    check("all thirteen pins land inside the map frame", not out_of_map,
          "(outside: %s)" % out_of_map)
    pin_numbers = sorted(st["n"] for st in pictured)
    check("pins are numbered 1-13", pin_numbers == list(range(1, 14)))

    # --- country colours ---------------------------------------------------
    palette = data.get("country_colors", {})
    missing_colour = [st["n"] for st in stories
                      if st["country"] not in palette]
    check("every story country has a palette colour", not missing_colour,
          "(missing: %s)" % missing_colour)
    bad_hex = [c for c, v in palette.items()
               if not (isinstance(v, str) and len(v) == 7
                       and v.startswith("#"))]
    check("palette entries are #rrggbb", not bad_hex, "(bad: %s)" % bad_hex)

    # --- date check --------------------------------------------------------
    dc = data.get("date_check", {})
    check("date check statement present", bool(dc.get("statement")))
    check("date check names excluded stories",
          len(dc.get("excluded", [])) >= 1,
          "(%d named)" % len(dc.get("excluded", [])))
    excl_bad = [e for e in dc.get("excluded", [])
                if not e.get("title") or not e.get("reason")]
    check("excluded stories carry a reason", not excl_bad)

    # --- strips ------------------------------------------------------------
    check("UTC strip has 5-8 stamps",
          5 <= len(data.get("utc_strip", [])) <= 8,
          "(%d)" % len(data.get("utc_strip", [])))
    check("numbers strip has 5-7 figures",
          5 <= len(data.get("numbers_strip", [])) <= 7,
          "(%d)" % len(data.get("numbers_strip", [])))
    check("how-sure legend has four labels",
          len(data.get("how_sure", [])) == 4)
    check("three top headlines",
          len(data.get("top_headlines", [])) == 3)

    # --- main.py contract --------------------------------------------------
    with open(MAIN, encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    imports = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.update(a.name.split(".")[0] for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imports.add(node.module.split(".")[0])
    check("main.py imports stdlib only", imports <= STDLIB,
          "(imports: %s)" % sorted(imports))
    check("main.py never imports PIL", "PIL" not in imports
          and "Pillow" not in imports)

    print()
    if failures:
        print("VERIFY FAILED: %d check(s) failed: %s"
              % (len(failures), ", ".join(failures)))
        return 1
    print("VERIFY OK: all checks passed (%d stories, %d regions)"
          % (len(stories), len(regions)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
