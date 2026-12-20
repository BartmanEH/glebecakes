# Sugar: Cakes by Alanna

The new glebecakes.com: a hand-written static site (no build step, no framework) for Alanna's custom cakes,
replacing the old Wix site "sugar".

- `index.html`, `style.css`, `app.js`: the page. Dark and light mode (follows the device, remembered once chosen).
- `cakes.js`: the gallery list, **made by** `tools/photos.py` from `photos/cakes.csv` and `photos/filters.csv`.
- `photos/`: see `photos/README.md` for adding new cake photos (`python3 tools/photos.py add`).

Preview locally: `python3 -m http.server 8792 --directory .` and open http://127.0.0.1:8792/

## State (2026-12-20)

- Draft only, not online. This repo is private; GitHub Pages and the domain are not set up.
- Full-size photos (`photos/originals/`, 208 MB) and `photos/photos.json` (old Wix names, some with customer
  names) are deliberately not in git: they are on Bart's work Mac and backed up (2026-12-20, all 249 checked) in OneDrive
  `Personal/Family/Alanna/website/photo originals/` (its README.txt says how to restore). Copy new originals there too.
- That OneDrive `website/SEO/` folder has the 2016 SEO work (old sitemap, meta tags, Bing/Yandex sign-ups).
- Wix Premium Light for "sugar" runs to **2027-01-15**, auto renew off. glebecakes.com is registered at
  Automattic (renews 2027-02-15), DNS pointing at Wix. Go live before 2027-01-15: Pages on, then DNS at Automattic.

## Before going public

- Bart or Alanna check the cake descriptions (written from the photos).
- Self-host the fonts (now loaded from Google).
- Test the "Write the email" quote button.
