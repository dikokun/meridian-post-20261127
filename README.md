# The Meridian Post — Friday 27 November 2026

One image that sums up the world news of Friday 27 November 2026, built for
the make.fun bounty `news-image-20261127`.

## What is in the page

- 44 stories from that one day: 3 illustrated heroes, 10 illustrated mid
  stories, and 31 one-line briefs with flags and confidence stripes.
- Every pictured story carries its datum inside the illustration (the seat
  arc is the 65/130 count, the candlesticks are the +4.2% day), a named wire
  source, and a confidence chip (OFFICIAL / REPORTED / ON RECORD / CLAIM).
- A six-number stat strip, a UTC wire-time timeline, a dot world map with
  pins 1–13 matching the pictured stories, and a DATE CHECK box that lists
  eight stories left out because they belong to other days.

## Layout of the code

- `slate.py` — the full news slate: stories, decks, sources, stat strip,
  timeline, date-check exclusions.
- `scenes.py` — the flat illustration library (13 scenes) and the flag
  painter used by the briefs.
- `mapdata.py` — the dot-grid world map data.
- `build.py` — the page layout engine; renders the 1024×1024 `entry.png`.
- `main.py` — the harness entrypoint: copies the committed `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png`.

## Rebuild

```
python3 build.py A .
```

requires Pillow and the bundled fonts in `fonts/`. The committed
`entry.png` is the exact file the judge sees.
