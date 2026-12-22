# Sugar: Cakes by Alanna

The new glebecakes.com: a hand-written static site (no build step, no framework) for Alanna's custom cakes,
replacing the old Wix site "sugar".

- `index.html`, `style.css`, `app.js`: the page. Dark and light mode (follows the device, remembered once chosen).
- `cakes.js`: the gallery list, **made by** `tools/photos.py` from `photos/cakes.csv` and `photos/filters.csv`.
- `fonts.css`, `fonts/`: the fonts (Caprasimo, Figtree), served from the site itself, not Google (2026-12-20). Latin
  subset only: text outside it (Greek, emoji, etc.) would show in the fallback font. Licence: `fonts/OFL.txt`.
- `photos/`: see `photos/README.md` for adding new cake photos (`python3 tools/photos.py add`).

- Search and sharing: `index.html`'s head has the canonical address (https://www.glebecakes.com/), link-preview
  tags with `og.jpg` (1200x630: owl, teapot, horse), and Bakery details for Google (JSON-LD). `sitemap.xml`, `robots.txt`.
- Old Wix addresses still in search results forward to the new page: `about/`, `menu/` (gallery), `pricing/`,
  `reviews/` (home), and the five `*-cake-gallery/` pages, which open the gallery with that filter
  (`/?filter=kids#cakes`). Any other old address shows `404.html`, which returns home after 3 seconds.

- Cart teaser: a card under the gallery links to The Sugar Cart, Alanna's porch treats page (repo
  BartmanEH/sugar-cart, https://cart.glebecakes.com/). `cart.svg` is its badge.

Preview locally: `python3 -m http.server 8792 --directory .` and open http://127.0.0.1:8792/

## State (2026-12-20)

- Live at https://www.glebecakes.com/ since 2026-12-20 (GitHub Pages from `main`, root; `CNAME` file). The bare
  glebecakes.com forwards to www. DNS: name servers at WordPress.com (Automattic, the registrar, Bart's account; switched
  from Wix 2026-12-20): apex A/AAAA = GitHub Pages addresses, www and cart = CNAME bartmaneh.github.io. No email on the domain.
  The old Wix site "sugar" stays at its Wix address until Premium lapses 2027-01-15 (auto renew off).
- Full-size photos (`photos/originals/`, 208 MB) and `photos/photos.json` (old Wix names, some with customer
  names) are deliberately not in git: they are on Bart's work Mac and backed up (2026-12-20, all 249 checked) in OneDrive
  `Personal/Family/Alanna/website/photo originals/` (its README.txt says how to restore). Copy new originals there too.
- That OneDrive `website/SEO/` folder has the 2016 SEO work (old sitemap, meta tags, Bing/Yandex sign-ups).
- Wix Premium Light for "sugar" runs to **2027-01-15**, auto renew off; nothing to cancel. glebecakes.com renews at
  Automattic 2027-02-15 (auto renew on).

## Before going public

- Google Search Console: done 2026-12-20 in Bart's Google account (domain property glebecakes.com, covers www and cart;
  DNS TXT google-site-verification record at WordPress.com; sitemap submitted, read OK). Bing Webmaster
  Tools: done 2026-12-20, imported from Search Console (signed in with the same Google account, read-only access to
  Search Console granted), site https://glebecakes.com/, sitemap submitted by hand. Facebook Sharing Debugger: checked
  2026-12-22. Its "Invalid Image Content Type" warning came from two `<img>` tags with no src (the hero photo and the
  photo viewer's picture), which Facebook reads as pictures at the page's own address. The hero now has a real src, and
  app.js creates the viewer's img. Rule: never leave an `<img>` without src in the HTML.

- Bart or Alanna check the cake descriptions (written from the photos).
- Test the "Write the email" quote button.
