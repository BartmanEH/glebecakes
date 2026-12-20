# Photos

## Adding new cake photos

1. Copy the photos into `photos/incoming/` (iPhone HEIC, JPG, PNG or WebP; any names).
2. In this folder's parent (`~/Developer/glebecakes`), run:
   `python3 tools/photos.py add`
   Each photo is moved into `originals/` with a neutral name (date taken + a short code, e.g. `2017-02-10-0494c256`),
   gets web copies, and gets a new row at the bottom of `cakes.csv`. Photos already here, and files that
   aren't photos, go to `incoming/skipped/`.
3. Open `photos/new-photos.html` to see what came in. Fill in each new row of `cakes.csv`: `description`
   (needed: a photo without one stays off the site), `groups`, and `featured` if it should show first.
   Claude can write the descriptions and suggest groups from that page.
4. Run `python3 tools/photos.py build`. It rebuilds `cakes.js` and stops with a PROBLEM line naming the row
   if something is wrong (a group that isn't a filter, a missing photo, a row listed twice).

New filter: add a row `key,Label` to `filters.csv` (e.g. `birthday,Birthdays`), use the key in `groups`, run build.
Gallery order: featured first (in `cakes.csv` order), then newest photo first, then photos with no date.

## What's here

- `originals/` (not in git; backup in OneDrive `Personal/Family/Alanna/website/photo originals/`): full-size photos as uploaded. The 249 from the Wix site were copied on 2026-12-20.
- `web/lg/` (1600 px on the long edge) and `web/sm/` (640 px): what the pages load. WebP, upright,
  camera data removed (no phone details or locations). PNGs are lossless so the logo stays sharp.
- `cakes.csv`: one row per cake (see the top of `tools/photos.py` for the columns). `filters.csv`: filter buttons.
- `photos.json`: the Wix photos only: their Wix name (`wix_name`, some contain customer names: keep this file
  out of anything public), old pages, Wix address, date, checksum.
- `site-*`: the logo, Alanna's About photo and an email icon from the old site; not in the gallery.

Known quirks:
- The coronation-dress photo was uploaded on its side (Wix shows it that way too); its web copies are turned upright.
  Rebuilding web copies with `photos.py` won't re-turn it: rotate the original once if they're ever remade.
- `2017-02-18-157a2a72-duplicate` is the same picture as `2017-02-18-157a2a72`; it's not in `cakes.csv`.
- 81 Wix photos carry no date, so they sort after all dated ones.
