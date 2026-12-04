# BrickWise — Masonry & Materials Calculators (V1, static site)

Brand (placeholder, changeable later): **BrickWise — Masonry & Materials Calculators**.
Lead tool: brick calculator. Supporting tools: gravel, mulch, cubic-yard, stair, mortar.
Traffic target: US / UK / Australia. Goal: rank on Google, earn from display ads later.

## Site URL (ONE place to change)

`SITE_URL.txt` holds the site URL. The real domain is bought (brickwisecalc.com, Dec 3, 2026):

```
https://www.brickwisecalc.com
```

Every page uses this value in its canonical link and JSON-LD. When the real domain
is bought, replace the string in `SITE_URL.txt` and in every page (one find/replace),
then re-run `python3 gen_sitemap.py`.

## URL structure (clean URLs — each page is a folder with index.html)

- `/` → `index.html` (homepage)
- `/brick-calculator/` → `brick-calculator/index.html`
- `/gravel-calculator/`, `/mulch-calculator/`, `/cubic-yard-calculator/`,
  `/stair-calculator/`, `/mortar-calculator/`
- `/guides/<slug>/` → `guides/<slug>/index.html` (plus `guides/index.html` listing them)
- `/about/`, `/privacy-policy/`, `/contact/`

Internal links are ROOT-RELATIVE (e.g. `/brick-calculator/`, never `../` and never
absolute URLs). This keeps the site portable until the domain is set.

## Shared files

- `styles.css` — the ONLY stylesheet. Link it as `<link rel="stylesheet" href="/styles.css">`.
- `_snippets.html` — the exact header and footer markup. Copy it VERBATIM into
  every page (only change the `aria-current="page"` marker on the nav link of the
  current page). Do not redesign the header/footer per page.
- `gen_sitemap.py` — generates `sitemap.xml` and `robots.txt` from the pages on
  disk. Run it after all pages exist: `python3 gen_sitemap.py`.

## Rules for every page (no exceptions)

1. Plain static HTML/CSS/JS only. No backend, no login, no API keys.
2. NO external requests: system fonts only (see styles.css), no Google Fonts, no
   CDN libraries, no third-party scripts, no external images. All images (if any)
   must be local — prefer pure CSS/SVG diagrams instead.
3. Unique `<title>` and `<meta name="description">` per page.
4. Semantic HTML: one `<h1>` per page, logical `<h2>`/`<h3>` order, `<main>`,
   `<header>`, `<footer>`, `<nav>`, `<section>`, `<article>` where sensible.
5. JSON-LD in `<head>` on every tool page: WebApplication (or
   SoftwareApplication) with `name` and `offers.price: 0`, plus FAQPage where the
   page has an FAQ, plus BreadcrumbList. About/Privacy/Contact/guides get
   BreadcrumbList (+ FAQPage where they have an FAQ).
6. NO placeholder or lorem text anywhere. No "coming soon", no "TODO", no
   "Lorem ipsum", no unfinished sections. Every page must be complete and
   publishable as written.
7. Mobile-first: the layout must work at 360px wide with no horizontal scroll.
   Test your pages at mobile width before finishing.
8. Calculators must WORK: plain client-side JS, sensible defaults pre-filled,
   results update on input, and results must be correct — hand-check the math
   (see the per-tool briefs). Show the formula used on the page.
9. Content must be real, useful, and specific — no filler. Guide articles are
   800+ words each. Tool intros are 150–300 words.
10. Every tool page links to its related guide article(s) and vice versa.
    Every page links back to the homepage and to at least two other tools.
