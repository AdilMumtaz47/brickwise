# BrickWise — Competitor Research (Dec 3, 2026)

Prepared Dec 3, 2026, ~20:05 PKT, at Adil's request in main chat (19:36 PKT):
"scrap all the data important things what all the site with this name of genure are using
which articals which keywords everything so what they all have i have and for upper hand."

## 1. What BrickWise already has (checked on disk, Dec 3, 15:04 UTC)

48 pages total on disk in `~/workspace/tool-website/`:

**15 tools:** brick, brick-veneer, chimney, combined-brick, concrete-block,
concrete, cubic-yard, gravel, mortar, mulch, paver, repointing, retaining-wall,
stair calculators + brick courses planner.

**28 guides** under `/guides/`, incl. brick types, bond patterns, sizes by
country, wall cost, footing, veneer, chimney/fireplace, house, pallet,
per-square-foot, pavers, retaining-wall blocks, gravel driveway, mortar per
1000 bricks, sand for a patio, build a brick wall, calculate bricks for a wall,
lintel, mortar mix ratios, mulch depth, repointing, stair rules, stone veneer,
1000-bricks cost, sand for mortar/paving, common calculator mistakes.

Plus home, about, contact, privacy-policy, guides index.

## 2. Competitors checked live (Dec 3, 15:06–15:07 UTC)

| Site | Tools | Guides / content depth |
|---|---|---|
| The Build Calculator — thebuildcalculator.com/concrete-masonry-calculators/ | 12: concrete, gravel-under-slab, asphalt, paver, rebar, mortar, brick, concrete block, sonotube, post-hole concrete, concrete weight, retaining wall | Project-guides section is EMPTY on the page; FAQ only. Thin. |
| CalcMyProject — calcmyproject.com/masonry-calculators/ | 7 masonry: brick, concrete block, retaining wall, paver, mortar, stone veneer, stucco | Only 4 guides: lay a paver patio, paver patio cost, build a retaining wall, retaining wall cost. |
| DoneInBrowser — doneinbrowser.com/concrete/ | 12 + gravel/cubic-yard: concrete, mix ratio, rebar, concrete weight, fence-post concrete, paver, asphalt, sand, gravel, concrete block, brick & mortar, stucco, retaining wall | No article guides — tool pages + FAQ only. Strong "project chain" internal linking. |
| CutOnceCalc — cutoncecalc.com/masonry/brick-calculator/ | 1 deep brick calculator (pallet count, price per brick, worked examples) | Worked examples + breakdown tables on the tool page itself. |
| YardstickMath — yardstickmath.com/brick-calculator/ | 1 deep brick calculator, cites BIA Technical Note 10, Interstate Brick cube counts | Reference tables (bricks + mortar bags by wall area), checked-date line. |
| Calcaholic / Calculator.dev | 1 deep brick calculator each, BIA counts, same-wall-different-size comparisons | Same pattern: formula shown, worked example, tables. |
| TheSiteMath | 11+ tools across trades: roofing, concrete, drywall, fencing, masonry, CMU | Roundup/blog style, not a masonry specialist. |
| Calculator.net / OmniCalculator / InchCalculator | Brick + concrete calculators, but basic counts only | Giants with thin masonry content — beatable on depth, not on authority. |

**Keyword angles they all use:** "how many bricks do I need", bricks per
square foot (modular 6.75–7/sq ft), bags of mortar per 100/1000 bricks
(~37 modular bricks per 80 lb bag), cost per square foot, "how many X for a
Y" phrasing, BIA Technical Note 10 as the authority citation, worked
examples with one named wall size, reference tables by wall area.

## 3. Gaps — what competitors have that BrickWise does not

Tools (in priority order — each is on 2+ competitor sites):
1. **Rebar calculator** — Build + DoneInBrowser + SiteMath. Pairs with the concrete calculator; slab jobs need it.
2. **Asphalt calculator** — Build + DoneInBrowser + Omni. Hot-mix tons from area/depth; driveway lane.
3. **Sand calculator** — DoneInBrowser. BrickWise has two sand guides but no tool; tons/yards/bags.
4. **Stone veneer calculator** — CalcMyProject. BrickWise has the guide only; flats sq ft + corners linear ft + boxes.
5. **Concrete weight calculator** — Build + DoneInBrowser + Omni. Slab weight, demolition debris / dumpster.
6. **Stucco calculator** — CalcMyProject + DoneInBrowser. Scratch/brown/finish coats.
7. **Sonotube / fence-post concrete calculator** — Build + DoneInBrowser. Deck footings and fence posts; small, high-intent searches.

Guides (competitors are THIN here — BrickWise's 28 already beat them; add
only the money/cost + step-by-step topics they do cover):
1. How to lay a paver patio (step-by-step) — CalcMyProject has it, BrickWise has only the count guide.
2. Retaining wall cost / paver patio cost — CalcMyProject's two cost guides.
3. Concrete slab cost — InchCalculator has a slab-cost tool; BrickWise has no cost guide for slabs.
4. Asphalt driveway cost — follows the asphalt calculator.
5. How to mix mortar / mortar types N, S, M — CalcMyProject mortar page covers Type N/S; BrickWise has ratios only.
6. Brick mailbox / brick steps — small "how many bricks for a …" topics in the same pattern as chimney/fireplace.

## 4. Where BrickWise is already ahead

- **Guide depth:** 28 guides vs 4 (CalcMyProject) and 0 (Build, DoneInBrowser).
- **Niche calculators nobody else has as separate tools:** brick veneer,
  chimney, combined-brick, repointing, courses planner.
- **Worked examples + formulas on tool pages** — matches the best single-tool
  sites (CutOnce, YardstickMath); keep that pattern on every new tool.

## 5. LAUNCH BLOCKERS — fix before the Dec 4 deploy (verified on disk)

1. **SITE_URL is still the placeholder.** `SITE_URL.txt` still says
   `https://www.brickwise.example`, and all 48 HTML files plus `sitemap.xml`
   and `robots.txt` still carry it — every canonical link and JSON-LD block
   points at the fake domain. Find/replace to `https://www.brickwisecalc.com`
   (www form, matching Cozy Nest) in every file.
2. **Sitemap is stale: 31 URLs listed, 48 pages on disk.** 17 pages are
   missing, including 8 calculators (brick-veneer, chimney, combined-brick,
   concrete-block, concrete, paver, repointing, retaining-wall) + the
   courses-planner tool + 8 guides (footing, common-mistakes,
   house, sand-for-patio, lintel, repointing, stone-veneer,
   which-sand-for-mortar-and-paving). Re-run `python3 gen_sitemap.py`
   AFTER the URL swap, then check the count is 48.
3. **robots.txt Sitemap line** also points at brickwise.example — fixed by
   the same regeneration.
4. Homepage title still says only "Free Brick, Gravel, Mulch & Stair
   Calculators" — it does not mention concrete, pavers, mortar or the other
   10 tools. Small fix, worth doing at deploy.

Note: new calculator/guide folders were still being added to disk at
15:00–15:01 UTC on Dec 3, so re-count pages at deploy time — the 48 above
may already be out of date.

## 6. Recommended next batch (after launch, not before)

- 6 new calculators, in order: rebar, asphalt, sand, stone veneer,
  concrete weight, stucco (+ sonotube/post-hole as 7th).
- 6 new guides, in order: lay a paver patio, retaining wall cost, concrete
  slab cost, asphalt driveway cost, how to mix mortar, brick mailbox/steps.
- Keep the house pattern on every new page: unique title/meta, formula
  shown, one worked example, FAQ, links to its tool/guide partner.
- Do NOT write new articles until the Dec 4 launch (domain connect +
  deploy + Search Console) is done — launch first, then the batch.
