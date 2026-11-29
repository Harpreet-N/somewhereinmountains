# SEO audit: Somewhere in Mountains

Site: https://somewhereinmountains.vercel.app (static, 20 indexable pages)
Date: 29 November 2026. Method: claude-seo (seo-audit, seo-page, seo-geo, seo-schema, seo-local, seo-agentic) plus its scripts `page_checks.py`, `content_quality.py`, `agentic_check.py` and `sitemap_discovery.py`.

## Score

| Category | Weight | Before | After |
|---|---|---|---|
| Technical | 22 | 88 | 95 |
| Content and E-E-A-T | 23 | 80 | 86 |
| On-page | 20 | 72 | 96 |
| Schema | 10 | 80 | 93 |
| Performance | 10 | 96 | 96 |
| AI search (GEO) | 10 | 62 | 90 |
| Images | 5 | 92 | 92 |
| **Total** | 100 | **81** | **93** |

The remaining gap is off-site: no custom domain, no Google Business Profile, one review. See ACTION-PLAN.md.

## What was already strong
- Every page is pre-rendered HTML: 1,900+ words on the home page without JavaScript.
- One H1 per page, no heading skips, canonical and Open Graph tags on every page, valid JSON-LD.
- Content quality score 91–97 on every page: no filler, no AI phrasing patterns.
- Lighthouse mobile: performance 96–100, accessibility, best practices and SEO 100.
- A real 404 page that returns HTTP 404 and is set to noindex.

## Findings and fixes

| # | Finding | Severity | Status |
|---|---|---|---|
| 1 | All 17 titles were 71–101 characters, so Google would cut them off | Medium | Fixed: 36–58 characters. The brand name is added only when it fits |
| 2 | 9 meta descriptions were 164–194 characters | Medium | Fixed: all 138–160 |
| 3 | 12 pages had empty links: the trek-card photo was a second, hidden link | Medium | Fixed: one real link per card, stretched over the whole card |
| 4 | No dedicated page per service, so "Trishuli rafting" or "Chitwan safari" had no landing page | High | Fixed: three service pages (see below) |
| 5 | robots.txt had no named groups for AI crawlers | Info | Fixed: search, assistant and training crawlers listed and allowed |
| 6 | No llms.txt | Info | Fixed: `/llms.txt` and `/llms-full.txt` |
| 7 | Sitemap had no `lastmod` | Low | Fixed: build date on every URL |
| 8 | Business schema: only `Country: Nepal` as area, no contact point | Low | Fixed: see SCHEMA-REPORT.md |
| 9 | Site lives on `*.vercel.app` | High | Owner action: buy the domain, then set `DOMAIN` in data.py |
| 10 | One review only | Medium | Owner action: ask past guests (see LOCAL-SEO-ANALYSIS.md) |
| 11 | No Google Search Console or Bing Webmaster Tools | High | Owner action |

## New service pages
| Page | Title | Covers |
|---|---|---|
| `/trekking-in-nepal.html` | Private Trekking in Nepal with a Local Guide | 7 treks, what is included, season table, 7 FAQs |
| `/trishuli-river-rafting.html` | Trishuli River Rafting from Kathmandu | 2 rafting trips, distance, experience, season, 4 FAQs |
| `/chitwan-safari.html` | Chitwan Safari with Trishuli Rafting | The 4-day combination, wildlife, season, 4 FAQs |

Each one has `Service` schema with an offer catalogue of its trips, breadcrumbs and FAQ schema. They are linked from every page's footer, from each other, from llms.txt and from the sitemap. All copy uses facts already on the site; nothing was invented.

## Checks after the fixes
- `page_checks.py`: 0 findings on all 20 pages.
- `agentic_check.py`: server-rendered, robots, AI groups and 404 all pass.
- 20/20 end-to-end tests pass; axe-core finds 0 violations on 22 pages.
