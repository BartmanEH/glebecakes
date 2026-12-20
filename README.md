# Sugar: Cakes by Alanna

The new glebecakes.com: a hand-written static site (no build step, no framework) for Alanna's custom cakes,
replacing the old Wix site "sugar".

- `index.html`, `style.css`, `app.js`: the page. Dark and light mode (follows the device, remembered once chosen).
- `cakes.js`: the gallery list, **made by** `tools/photos.py` from `photos/cakes.csv` and `photos/filters.csv`.
- `photos/`: see `photos/README.md` for adding new cake photos (`python3 tools/photos.py add`).

- Search and sharing: `index.html`'s head has the canonical address (https://www.glebecakes.com/), link-preview
  tags with `og.jpg` (1200x630: owl, teapot, horse), and Bakery details for Google (JSON-LD). `sitemap.xml`, `robots.txt`.
- Old Wix addresses still in search results forward to the new page: `about/`, `menu/` (gallery), `pricing/`,
  `reviews/` (home), and the five `*-cake-gallery/` pages, which open the gallery with that filter
  (`/?filter=kids#cakes`). Any other old address shows `404.html`, which returns home after 3 seconds.

- Cart teaser: a card under the gallery links to The Sugar Cart, Alanna's porch treats page (repo
  BartmanEH/sugar-cart, now https://bartmaneh.github.io/sugar-cart/, later https://cart.glebecakes.com/). `cart.svg` is its badge.

Preview locally: `python3 -m http.server 8792 --directory .` and open http://127.0.0.1:8792/

## State (2026-12-20)

- Draft for review, online since 2026-12-20 at https://bartmaneh.github.io/glebecakes/ (repo public, GitHub Pages
  from `main`, root). glebecakes.com still shows the old Wix site; the domain is not moved yet (no CNAME file).
- Full-size photos (`photos/originals/`, 208 MB) and `photos/photos.json` (old Wix names, some with customer
  names) are deliberately not in git: they are on Bart's work Mac and backed up (2026-12-20, all 249 checked) in OneDrive
  `Personal/Family/Alanna/website/photo originals/` (its README.txt says how to restore). Copy new originals there too.
- That OneDrive `website/SEO/` folder has the 2016 SEO work (old sitemap, meta tags, Bing/Yandex sign-ups).
- Wix Premium Light for "sugar" runs to **2027-01-15**, auto renew off. glebecakes.com is registered at
  Automattic (renews 2027-02-15), DNS pointing at Wix. Go live before 2027-01-15: Pages on, then DNS at Automattic.

## Before going public

- After the domain moves: switch the cart card's link to https://cart.glebecakes.com/ (and the cart page's cake link to
  https://www.glebecakes.com/).
- Also after the domain moves: verify glebecakes.com in Google Search Console and Bing Webmaster Tools, submit
  `sitemap.xml`, and check a shared link with Facebook's Sharing Debugger.

- Bart or Alanna check the cake descriptions (written from the photos).
- Self-host the fonts (now loaded from Google).
- Test the "Write the email" quote button.
