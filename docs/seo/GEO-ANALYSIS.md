# GEO: visibility in AI search (ChatGPT, Claude, Perplexity, Google AI Overviews)

## Crawler access
| Crawler | Purpose | Status |
|---|---|---|
| OAI-SearchBot, ChatGPT-User | ChatGPT search and browsing | Allowed (named group) |
| Claude-SearchBot, Claude-User | Claude search and browsing | Allowed |
| PerplexityBot, Perplexity-User | Perplexity | Allowed |
| Googlebot, Bingbot, Applebot, DuckAssistBot | Search and AI answers | Allowed |
| GPTBot, ClaudeBot, Google-Extended, Applebot-Extended, CCBot, meta-externalagent | Model training | Allowed |

Training crawlers are allowed on purpose: a small guide business gains from AI models knowing it exists. To opt out, change the `AI_TRAIN` group in `robots_txt()` in build.py to `Disallow: /`. No `Content-Signal` line was added; Google does not act on it.

## llms.txt
- `/llms.txt`: H1, one-paragraph summary, contact, pick-up areas, services, every trip with its length and description, planning pages, the eight most common questions.
- `/llms-full.txt`: the readable text of every page (about 100 KB).
Both are rebuilt from `data.py`, so they never drift from the site. llms.txt is a community proposal; Google ignores it, but some assistants and Lighthouse read it.

## Citability
- Strong: pages are server-rendered; each trip page has a facts table (days, highest point, difficulty, start and end, accommodation); FAQ answers are short, direct and self-contained.
- Strong: clear entity. Jenish is a `Person` linked to the `TravelAgency` with `worksFor`/`founder`, Instagram in `sameAs`.
- Added: service pages answer the category questions people ask assistants ("rafting near Kathmandu", "Chitwan safari with a local guide").
- Gap: few third-party mentions. Assistants cite TripAdvisor, Google reviews and travel blogs. Business profiles and reviews (ACTION-PLAN.md 3–7) are the biggest GEO lever now.

## Note
FAQ rich results in Google ended on 7 May 2026. The FAQPage schema stays because it is accurate and assistants still read it, but it will not produce rich snippets.
