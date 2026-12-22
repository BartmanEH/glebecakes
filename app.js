const $ = id => document.getElementById(id), root = document.documentElement;
/* 2026-12-22: the photo viewer's img is made here, not in index.html, so the page never holds an img with no src
   (bad markup; first suspected for a Facebook warning, which turned out to be Facebook's own record). */
$("box").prepend(Object.assign(document.createElement("img"), { id: "boxImg", alt: "" }));
/* BEFORE: Wix image addresses sized by Wix. NOW (2026-12-20): local web copies,
   "lg" = 1600 px and "sm" = 640 px on the long edge, made from photos/originals. */
const pic = (c,size) => `photos/web/${size}/${c.id}.webp`;

/* Dark / light switch: remembered once used, otherwise follows the device. */
const saved = () => { try { return localStorage.getItem("theme") } catch { return null } };
const setTheme = t => { root.dataset.theme = t; $("theme").setAttribute("aria-checked", t === "dark") };
setTheme(root.dataset.theme);
$("theme").onclick = () => {
  const t = root.dataset.theme === "dark" ? "light" : "dark";
  setTheme(t); try { localStorage.setItem("theme", t) } catch {}
};
matchMedia("(prefers-color-scheme: dark)").addEventListener("change", e => { if (!saved()) setTheme(e.matches ? "dark" : "light") });

/* Opening: pick a thumbnail, the headline and photo follow. */
const stars = CAKES.filter(c => c.not);
const show = i => {
  $("not").textContent = `That’s not ${stars[i].not}.`;
  $("heroImg").src = pic(stars[i],"lg"); $("heroImg").alt = `${stars[i].alt}, made of cake`;
  [...$("picker").children].forEach((b,n) => b.setAttribute("aria-pressed", n === i));
};
stars.forEach((c,i) => {
  const b = document.createElement("button"); b.type = "button"; b.setAttribute("aria-label", c.alt);
  b.innerHTML = `<img src="${pic(c,"sm")}" width="480" height="640" alt="">`;
  b.onclick = () => show(i); $("picker").append(b);
});
show(0);

/* Gallery and filters */
/* 245 cakes: show 24 at a time (a multiple of the 4 and 2 columns) so the page stays light. */
const PAGE = 24;
let list = CAKES, at = 0, shown = 0;
const tile = (c,i) => {
    const b = document.createElement("button"); b.type = "button";
    b.innerHTML = `<img src="${pic(c,"sm")}" width="480" height="640" loading="lazy" alt="${c.alt}">`;
    b.onclick = () => { open(i); $("box").showModal() }; return b;
};
const more = () => {
  $("grid").append(...list.slice(shown, shown + PAGE).map((c,n) => tile(c, shown + n)));
  shown = Math.min(shown + PAGE, list.length);
  $("more").hidden = shown >= list.length;
  $("more").textContent = `Show more cakes (${list.length - shown} more)`;
};
$("more").onclick = more;
const draw = g => {
  list = g ? CAKES.filter(c => c.groups.includes(g)) : CAKES;
  shown = 0; $("grid").replaceChildren(); more();
  [...$("filters").children].forEach(b => b.setAttribute("aria-pressed", b.dataset.g === g));
};
/* Filter buttons come from photos/filters.csv (via cakes.js). */
[["","All"], ...FILTERS].forEach(([g,t]) => {
  const b = document.createElement("button"); b.type = "button"; b.dataset.g = g; b.textContent = t;
  b.onclick = () => draw(g); $("filters").append(b);
});
/* BEFORE: always opened on All. WHY: old Wix gallery addresses (e.g. /kids-cake-gallery) forward here with
   ?filter=kids so they land on the same cakes (2026-12-20). NOW: ?filter=<key> picks that filter. */
const asked = new URLSearchParams(location.search).get("filter");
draw(FILTERS.some(([g]) => g === asked) ? asked : "");

/* Large photo */
const open = i => { at = (i + list.length) % list.length; const c = list[at];
  $("boxImg").src = pic(c,"lg"); $("boxImg").alt = c.alt; $("boxCap").textContent = c.alt };
$("prev").onclick = () => open(at - 1); $("next").onclick = () => open(at + 1);
$("close").onclick = () => $("box").close();
$("box").onclick = e => { if (e.target === $("box")) $("box").close() };
$("box").onkeydown = e => { if (e.key === "ArrowLeft") open(at - 1); if (e.key === "ArrowRight") open(at + 1) };

/* Quote form: one week's notice, then hands over to the visitor's email app. */
const f = $("form"), d = new Date(); $("year").textContent = d.getFullYear();
d.setDate(d.getDate() + 7);
f.date.min = [d.getFullYear(), String(d.getMonth()+1).padStart(2,"0"), String(d.getDate()).padStart(2,"0")].join("-");
f.onsubmit = e => {
  e.preventDefault();
  const body = `Occasion: ${f.occasion.value}\nDate needed: ${f.date.value}\nServings: ${f.servings.value}\n\n${f.idea.value}\n\n(Attach any photos here.)`;
  location.href = `mailto:alannascakes@gmail.com?subject=${encodeURIComponent("Cake request: " + f.occasion.value)}&body=${encodeURIComponent(body)}`;
  $("sent").textContent = "Your email app should open now. If it doesn’t, write to alannascakes@gmail.com.";
};
