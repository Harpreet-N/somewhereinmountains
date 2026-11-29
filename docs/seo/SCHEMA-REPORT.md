# Schema report

All JSON-LD is generated in `source/build.py` from `data.py`, uses absolute URLs and contains only facts shown on the site.

| Page | Types |
|---|---|
| Home | TravelAgency, WebSite, Person |
| Service pages (3) | Service with OfferCatalog of TouristTrip, BreadcrumbList, FAQPage |
| Trip pages (10) | TouristTrip, BreadcrumbList, FAQPage |
| Tours | ItemList, BreadcrumbList |
| Guide | ProfilePage, Person |
| FAQ | FAQPage, BreadcrumbList |

## Changes
- TravelAgency `areaServed`: Nepal plus Kathmandu, Pokhara, Annapurna, Langtang, Everest region, Manaslu, Chitwan National Park and Trishuli River.
- TravelAgency `contactPoint`: reservations, WhatsApp number, email, English, link to the inquiry page. Added `knowsLanguage` and `slogan`.
- Person: `worksFor` the business and `knowsAbout` the regions and activities.
- New `Service` blocks on the service pages, each listing its trips as offers.

## Left out on purpose
- `aggregateRating`: one review is not enough, and self-hosted ratings on a business no longer get stars in Google.
- `geo` coordinates and a street address: Jenish works as a service-area guide without a public office.
- `priceRange` and offer prices: every trip is quoted personally.
- FAQPage gives no rich results any more (info only, kept for AI assistants).

Validate after deploy with https://validator.schema.org and Google's Rich Results Test.
