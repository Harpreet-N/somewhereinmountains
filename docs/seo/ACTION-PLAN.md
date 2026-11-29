# Action plan

## Done in the code
1. Titles under 60 and descriptions under 160 characters on every page. The build now warns if one gets too long.
2. Three service landing pages: trekking, Trishuli rafting, Chitwan safari.
3. No empty links on trek cards.
4. robots.txt with named groups for AI search, assistant and training crawlers.
5. `/llms.txt` (summary with links) and `/llms-full.txt` (every page as text).
6. Sitemap `lastmod`.
7. Richer schema: areaServed, contactPoint, worksFor and knowsAbout, Service pages.

## For you or Jenish (in this order)
1. **Buy the domain** (somewhereinmountains.com). Add it in Vercel, change `DOMAIN` in `source/data.py`, rebuild and push. All canonicals, the sitemap, robots.txt and llms.txt follow it.
2. **Google Search Console**: add the domain, submit `sitemap.xml`, and request indexing for the home page and the three service pages.
3. **Google Business Profile** for Jenish: service-area business, primary category "Tour operator" (secondary: "Trekking agency" or "Rafting"), service area Kathmandu, Pokhara and Chitwan. Hide the street address unless he has a public office. Use exactly the phone number and name on the website.
4. **Bing Webmaster Tools** (import from Search Console) and **Bing Places**. ChatGPT search draws on Bing.
5. **Apple Business Connect**, so Siri and Apple Maps know the business.
6. **Reviews**: send past guests the Google review link and the website review form. Aim for 5+ before adding a rating to the schema.
7. **TripAdvisor** listing as a tour operator. It is one of the sources AI assistants quote most for trekking.
8. Link the website from the Instagram bio.
9. Optional: once a few photos of Jenish exist on other sites (agency partner page, blog features), add those URLs to `sameAs`.
