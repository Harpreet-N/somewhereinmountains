"""Travel guides. Each answers one question people search before a trek and links to the trips it covers.

Facts here are either already on the site (trip data, FAQ) or checked against the sources listed per guide.
Rules and fees in Nepal change often: re-check the permits guide each season and update REVIEWED.

Text format per section: ("Heading", [blocks]). A block is a paragraph string, or ("ul", [items]),
or ("table", [header row], [rows]). Plain text only; build.py escapes it. Links: [label](page.html).
"""

REVIEWED = "2026-11-30"

GUIDES = [
    {"slug": "best-time-to-trek-in-nepal", "img": "gal-9", "alt": "Sunrise over the Annapurnas from a teahouse window",
     "title": "Best Time to Trek in Nepal, Month by Month",
     "crumb": "Best time to trek",
     "meta": "When to trek in Nepal: autumn and spring for clear views, winter for quiet lower trails, monsoon to avoid. Best months for every trek, rafting and Chitwan.",
     "lede": "Two seasons give the clearest mountain views, one is cold but quiet, and one is best avoided on the trail. Here is how the year looks for each trip.",
     "sections": [
        ("The short answer", [
            "October to November and March to May. Autumn has the clearest mountain views after the monsoon has washed the air clean. Spring is warmer, and the rhododendron forests on the lower trails are in bloom.",
            "June to August is monsoon. Most trails are wet, clouds hide the peaks, and the rivers run too high for rafting. December to February is cold higher up, but lower treks such as Poon Hill and Langtang are still good, and the trails are much quieter."]),
        ("Season by season", [
            ("ul", ["Autumn (October to November): the classic season. Stable weather, sharp views, busy trails on the big routes. Book early for Everest Base Camp.",
                    "Winter (December to February): cold nights and possible snow on high passes. A good time for shorter, lower treks if you dress warmly. Chitwan is at its most comfortable.",
                    "Spring (March to May): warmer days, rhododendrons in bloom, more haze in the afternoons. Good for every trek on this site.",
                    "Monsoon (June to August): heavy rain on most routes, leeches in the forests, and flights to Lukla often cancelled. Rafting on the Trishuli stops.",
                    "September: the monsoon fades during the month. The Manaslu Circuit already opens in September."])]),
        ("Best months for each trip", ["TRIP_SEASONS"]),
        ("Month by month", ["SEASON_TABLE"]),
        ("Rafting and Chitwan", [
            "The Trishuli is rafted from October to May, when the water is high enough for good rapids but safe. Chitwan National Park is best from October to April. From November to February mornings are misty and cool, which is when many people combine a trek with a few days on the river and in the jungle. See [Trishuli rafting](trishuli-river-rafting.html) and [Chitwan safari](chitwan-safari.html)."]),
        ("Planning around the weather", [
            ("ul", ["Keep one or two spare days at the end of an Everest trip: flights to and from Lukla depend on the weather.",
                    "In peak season, lodges on the busiest routes fill up. Private treks can start a day earlier or later to avoid the crowds.",
                    "Whatever the month, nights above 3,500 m are cold. See the [packing list](nepal-trekking-packing-list.html)."])]),
     ],
     "trips": ["poonhill", "langtang", "abc", "ebc", "manaslu"],
     "faqs": [
        ("What is the best month to trek in Nepal?", "October and November for the clearest views, and April for warm days and rhododendrons. Both are the busiest times on the main routes."),
        ("Can I trek in Nepal in winter?", "Yes. Lower treks such as Poon Hill and the Langtang Valley are good from December to February if you bring warm layers. High passes such as the Larkya La on the Manaslu Circuit can be closed by snow."),
        ("Can I trek during the monsoon?", "It is possible on some routes, but trails are wet and the mountains are usually in cloud. The treks on this site are planned outside June to August."),
     ],
     "sources": [("Lonely Planet: Getting around Nepal", "https://www.lonelyplanet.com/articles/getting-around-nepal")]},

    {"slug": "nepal-trekking-permits", "img": "gal-1", "alt": "Prayer flags on the trail to Annapurna Base Camp",
     "title": "Nepal Trekking Permits by Region",
     "crumb": "Trekking permits",
     "meta": "Which permits you need for Annapurna, Langtang, Everest, Manaslu and Pikey Peak treks, the licensed guide rule, and what changed in 2026.",
     "lede": "Every trekking region in Nepal has its own permit. Here is what each trek on this site needs, and the rules that apply to everyone.",
     "sections": [
        ("You need a licensed guide", [
            "Since April 2023, foreign trekkers need a licensed guide on most trekking routes in Nepal, including the national parks and conservation areas. Permits are arranged through a government-registered trekking agency. Jenish arranges them through his partner agency before the trek, so you don't have to queue at an office in Kathmandu."]),
        ("Permits for each trek", [
            ("table", ["Trek", "Region", "Permits"], [
                ["[Annapurna Base Camp](annapurna-base-camp-trek.html), [Poon Hill](ghorepani-poon-hill-trek.html), [North Annapurna Base Camp](north-annapurna-base-camp-trek.html)", "Annapurna", "Annapurna Conservation Area Permit (ACAP)"],
                ["[Langtang Valley](langtang-valley-trek.html)", "Langtang", "Langtang National Park permit"],
                ["[Everest Base Camp](everest-base-camp-trek.html)", "Everest (Khumbu)", "Sagarmatha National Park permit and the Khumbu Pasang Lhamu Rural Municipality permit"],
                ["[Manaslu Circuit](manaslu-circuit-trek.html)", "Manaslu (restricted area)", "Manaslu Restricted Area Permit, Manaslu Conservation Area Permit (MCAP), and ACAP for the last part of the circuit"],
                ["[Pikey Peak](pikey-peak-trek.html)", "Lower Solukhumbu", "A local area entry permit"]])]),
        ("What about the TIMS card?", [
            "The TIMS card (Trekkers' Information Management System) used to be needed almost everywhere. The rules have changed several times since 2023 and still differ between regions: the Everest region uses its own local permit instead, and in other regions travel agencies and websites disagree about whether it is still required. Jenish checks the current rule for your route when you plan the trip, and arranges a TIMS card if it is needed."]),
        ("Restricted areas: solo trekkers allowed since 2026", [
            "The Manaslu Circuit runs through a restricted area. Until March 2026, the restricted area permit was only issued to groups of at least two foreign trekkers. Nepal's Department of Immigration removed that minimum in March 2026, so you can now trek Manaslu on your own. The licensed guide is still required."]),
        ("What you need to bring", [
            ("ul", ["Your passport, valid for at least six months, and a copy of it.",
                    "Travel insurance that covers trekking up to your highest altitude and helicopter evacuation. See [altitude sickness](altitude-sickness-trekking-nepal.html).",
                    "Permits are checked at entry points along the trail, so your guide carries them and shows them at each checkpoint."])]),
        ("Fees", [
            "Permit fees are set by the national park, conservation area or local municipality, and they change. Your personal quote lists every permit for your route at the current fee, so there are no surprises on the trail."]),
     ],
     "trips": ["abc", "langtang", "ebc", "manaslu", "pikey"],
     "faqs": [
        ("Can I trek in Nepal without a guide?", "On most routes, no. Since April 2023 foreign trekkers need a licensed guide in Nepal's national parks, conservation areas and restricted areas."),
        ("Do I need a TIMS card?", "It depends on the region. The Everest region does not use it. Elsewhere the rule has changed several times, so it is checked for your route when you plan the trip."),
        ("Can I do the Manaslu Circuit alone?", "Yes, since March 2026 the restricted area permit is also issued to a single trekker. You still need a licensed guide."),
        ("Where do I get my permits?", "Jenish arranges them through his partner agency before the trek. You only need to send your passport details."),
     ],
     "sources": [("Asia News Network: Nepal immigration eases rules for solo trekkers in restricted areas (March 2026)", "https://asianews.network/?p=264020"),
                 ("The Longest Way Home: About trekking permits in Nepal", "https://www.thelongestwayhome.com/travel-resources/trekking/trekking-permits-nepal.html")]},

    {"slug": "altitude-sickness-trekking-nepal", "img": "gal-8", "alt": "Porters on the moraine near Everest Base Camp",
     "title": "Altitude Sickness on Nepal Treks: Signs and Prevention",
     "crumb": "Altitude sickness",
     "meta": "How altitude sickness starts, the warning signs of AMS, HAPE and HACE, safe ascent rates, and how altitude is handled on treks with Jenish.",
     "lede": "Altitude sickness can affect anyone, fit or not, from about 2,500 m. Going up slowly prevents most of it, and recognising the signs early keeps it from becoming dangerous.",
     "sections": [
        ("How high each trek goes", ["TRIP_ALTITUDES"]),
        ("Go up slowly", [
            "Your body needs time to adjust to thinner air. The first few days at a new altitude matter most. The guidance from the CDC and the Wilderness Medical Society:",
            ("ul", ["Don't go from low altitude to a sleeping altitude above 2,750 m in one day.",
                    "Above 3,000 m, sleep no more than 500 m higher than the night before.",
                    "Add a rest day at the same altitude for every 1,000 m you climb.",
                    "Avoid alcohol and hard exercise for the first two days at a new altitude.",
                    "Climb high during the day if you like, but sleep lower."]),
            "The itineraries for [Everest Base Camp](everest-base-camp-trek.html) and the [Manaslu Circuit](manaslu-circuit-trek.html) include acclimatisation days for this reason. Shorter treks like [Poon Hill](ghorepani-poon-hill-trek.html) stay low enough that most people feel little more than shortness of breath on the stairs."]),
        ("Warning signs", [
            ("ul", ["Acute mountain sickness (AMS): headache, together with tiredness, nausea, loss of appetite, dizziness or poor sleep. Common and mild if you stop going up.",
                    "High altitude pulmonary oedema (HAPE): breathlessness even at rest, a cough, tightness in the chest. This is an emergency.",
                    "High altitude cerebral oedema (HACE): confusion, unsteady walking, unusual drowsiness. This is an emergency."]),
            "Mild symptoms mean: don't go higher until they are gone. Symptoms that get worse, or any sign of HAPE or HACE, mean going down straight away. Descending even a few hundred metres usually helps quickly."]),
        ("How Jenish handles altitude", [
            ("ul", ["A slow pace and acclimatisation days built into every high itinerary.",
                    "Morning and evening check-ins with a pulse oximeter, tracking your oxygen level and resting heart rate so early signs are noticed.",
                    "If symptoms appear, you slow down, rest or go down. Nobody pushes on for the sake of the plan.",
                    "Travel insurance that covers helicopter evacuation is required for every trek."])]),
        ("Before you go", [
            "Talk to a travel doctor, especially if you have a heart or lung condition, or if you are thinking about medicine to help acclimatisation. Tell Jenish about any health conditions when you plan the trip. Nothing can rule out altitude sickness completely, but a slow ascent and honest check-ins make it rare and manageable.",
            "This page is general information, not medical advice."]),
     ],
     "trips": ["ebc", "manaslu", "abc", "langtang"],
     "faqs": [
        ("At what altitude does altitude sickness start?", "It can start from about 2,500 m, and becomes more likely above 3,000 m, especially if you go up quickly."),
        ("Does being fit protect against altitude sickness?", "No. Fitness makes the walking easier but does not change how your body adapts to altitude. A slow ascent is what helps."),
        ("What should I do if I get a headache at altitude?", "Stop going higher, rest, drink water and tell your guide. If it gets worse, or you feel breathless at rest or confused, go down immediately."),
     ],
     "sources": [("CDC Yellow Book: High-altitude travel and altitude illness", "https://www.cdc.gov/yellow-book/hcp/environmental-hazards-risks/high-altitude-travel-and-altitude-illness.html"),
                 ("CDC: Travel to high altitudes", "https://wwwnc.cdc.gov/travel/page/travel-to-high-altitudes"),
                 ("TravelHealthPro (UK): Altitude illness", "https://travelhealthpro.org.uk/disease/12/altitude-illness")]},

    {"slug": "nepal-trekking-packing-list", "img": "gal-6", "alt": "A stone path climbing into the clouds near Ghorepani",
     "title": "Nepal Trekking Packing List for Teahouse Treks",
     "crumb": "Packing list",
     "meta": "What to pack for a teahouse trek in Nepal: layers, boots, sleeping bag, documents and small things that matter, plus what you can rent in Kathmandu or Pokhara.",
     "lede": "Teahouse trekking needs less than you think. Pack light, pack in layers, and rent the bulky things locally.",
     "sections": [
        ("Clothing: think in layers", [
            "Mornings and nights are cold, middays can be warm, and the weather changes fast. Layers you can add and remove work better than one thick jacket.",
            ("ul", ["Thermal base layers, top and bottom",
                    "Two or three quick-dry T-shirts",
                    "A fleece or light insulating layer",
                    "A warm down or synthetic jacket for evenings and early starts",
                    "A waterproof rain jacket",
                    "Trekking trousers, plus warm trousers for the lodge",
                    "Warm hat, sun hat and gloves",
                    "Trekking socks, several pairs"])]),
        ("Footwear", [
            ("ul", ["Walking boots that are already broken in. New boots cause blisters on long stone stairs.",
                    "Light shoes or sandals for the evenings in the lodge"])]),
        ("Sleeping and gear", [
            ("ul", ["A sleeping bag for the higher teahouses, where rooms are unheated",
                    "A daypack of about 25 to 35 litres for what you carry yourself",
                    "Trekking poles, which help a lot on the long descents",
                    "A headlamp",
                    "A refillable water bottle and a way to treat water",
                    "Sunglasses and strong sunscreen: the sun is fierce at altitude",
                    "A power bank. Charging in teahouses is possible but often costs extra higher up"])]),
        ("Health and small things", [
            ("ul", ["Blister plasters and your personal medicines",
                    "Lip balm with sun protection",
                    "Toilet paper and hand sanitiser",
                    "Some snacks you like from home"]),
            "Jenish carries a trail comfort kit with ginger-lemon-honey, masala tea, electrolytes and blister care for the rest stops, and a pulse oximeter for the daily altitude check-ins."]),
        ("Documents and money", [
            ("ul", ["Passport and a copy",
                    "Travel insurance details, including helicopter evacuation cover",
                    "Cash in Nepali rupees for drinks, snacks, showers and charging. There are few or no cash machines on the trail."])]),
        ("Rent it in Thamel or Lakeside", [
            "You don't need to buy expensive gear for one trek. Jenish meets you the day before departure in Thamel (Kathmandu) or Lakeside (Pokhara) to check your kit and rent anything missing, such as a down jacket or sleeping bag, at local prices. He can also help you set up a Nepali SIM or eSIM."]),
        ("For rafting and Chitwan", [
            ("ul", ["Rafting: swimwear or quick-dry clothes, sandals that strap on, sunscreen and a change of dry clothes. Helmet, life jacket and paddle jacket are included.",
                    "Chitwan: clothes in neutral colours, long sleeves for the evening, and insect repellent."])]),
     ],
     "trips": ["poonhill", "langtang", "abc", "trishuli-day"],
     "faqs": [
        ("Do I need a sleeping bag for a teahouse trek?", "Yes, for most treks. Rooms higher up are unheated and blankets are not always enough. You can rent one in Kathmandu or Pokhara."),
        ("How heavy should my bag be?", "Keep what you carry yourself light: water, layers, snacks, sun protection and your documents, in a 25 to 35 litre daypack."),
        ("Can I rent trekking gear in Nepal?", "Yes. Thamel in Kathmandu and Lakeside in Pokhara have many rental shops. Jenish helps you check your gear and rent what's missing the day before you start."),
     ],
     "sources": []},

    {"slug": "first-trek-in-nepal", "img": "gal-3", "alt": "Stupa and prayer flags in the Langtang Valley",
     "title": "Your First Trek in Nepal: How to Choose and Prepare",
     "crumb": "First trek in Nepal",
     "meta": "Planning your first Himalayan trek? Which routes suit beginners, how fit you need to be, what a day on the trail looks like, and how to plan it.",
     "lede": "You don't need to be an athlete or have trekked before. You need a route that fits your time and fitness, a slow pace, and someone who knows the trail.",
     "sections": [
        ("Good first treks", [
            "If you're active and walk regularly, these are good first treks:",
            ("ul", ["[Ghorepani Poon Hill](ghorepani-poon-hill-trek.html): 4 days from Pokhara, up to 3,210 m. The shortest way to see a big Himalayan sunrise.",
                    "[Langtang Valley](langtang-valley-trek.html): 7 days from Kathmandu by road, no flight needed. Tamang villages and yak pastures up to 3,870 m.",
                    "[Pikey Peak](pikey-peak-trek.html): 6 days, quiet, with a panorama that includes Everest.",
                    "[Annapurna Base Camp](annapurna-base-camp-trek.html): 8 days from Pokhara into a ring of 7,000 m and 8,000 m peaks. More demanding, still a classic first trek."]),
            "[Everest Base Camp](everest-base-camp-trek.html), the [Manaslu Circuit](manaslu-circuit-trek.html) and [North Annapurna Base Camp](north-annapurna-base-camp-trek.html) suit people with some multi-day hiking behind them. Not sure? Try the trek finder on the [home page](index.html) or [compare all treks](tours.html)."]),
        ("How fit do you need to be?", [
            "Expect five to six hours of walking on most days, with long stone staircases up and down. Regular walks or hikes at home are the best preparation. In the weeks before, add some longer walks with a light backpack, and stairs if you can. The pace on a private trek is yours, and rest days can be added."]),
        ("What a day on the trail looks like", [
            ("ul", ["Breakfast in the teahouse, then walking in the cool morning.",
                    "A long lunch break in a village along the way.",
                    "Arrival at the next teahouse in the afternoon, time to rest, wash and look around.",
                    "Dinner, often dal bhat, cooked on the spot, and an early night.",
                    "On high treks, a morning and evening altitude check-in with a pulse oximeter."]),
            "Teahouses and family lodges offer simple rooms, often with shared bathrooms higher up. North Annapurna Base Camp is a camping trek."]),
        ("Can I go alone?", [
            "Yes. Many guests come on their own. You still trek with a licensed guide, which Nepal's rules require on most routes, so you're never really alone on the trail. Since 2026 this is also possible on restricted routes like Manaslu. See [trekking permits](nepal-trekking-permits.html)."]),
        ("How planning works", ["TRIP_STEPS"]),
        ("Read next", [
            ("ul", ["[Best time to trek in Nepal](best-time-to-trek-in-nepal.html)",
                    "[Altitude sickness: signs and prevention](altitude-sickness-trekking-nepal.html)",
                    "[Packing list](nepal-trekking-packing-list.html)",
                    "[Getting to the trailheads](getting-to-nepal-trailheads.html)"])]),
     ],
     "trips": ["poonhill", "langtang", "pikey", "abc"],
     "faqs": [
        ("Which trek is best for beginners in Nepal?", "Poon Hill if you have four days, Langtang Valley if you have a week and want to avoid flights, and Annapurna Base Camp if you're fit and want big peaks up close."),
        ("Do I need trekking experience?", "No. Regular walking or hiking at home is enough for the easier treks. Tell Jenish what you've done and he'll suggest a route that fits."),
        ("Is it safe to trek in Nepal as a first-timer?", "With a licensed guide, a sensible route and a slow ascent, yes. Altitude and weather are the main risks, and both are managed by planning and daily check-ins."),
     ],
     "sources": []},

    {"slug": "getting-to-nepal-trailheads", "img": "hero-tours", "alt": "Machhapuchhre (Fishtail) rising above the clouds, Annapurna Sanctuary",
     "title": "Getting to Nepal's Trailheads from Kathmandu",
     "crumb": "Getting to the trailheads",
     "meta": "How you get from Kathmandu to the start of each trek: the road to Syabrubesi, Pokhara by road or air, Lukla flights via Ramechhap, Manaslu and the Trishuli.",
     "lede": "Every trip starts and ends in Kathmandu or Pokhara. Here is how you get from there to the trail, and how long it takes.",
     "sections": [
        ("Arriving in Nepal", [
            "International flights land in Kathmandu. Jenish meets you the day before the trek in Thamel (Kathmandu) or Lakeside (Pokhara) to check your gear and go through the plan. Transport to and from the trailhead is listed in your personal quote."]),
        ("Langtang Valley: by road", [
            "The [Langtang Valley trek](langtang-valley-trek.html) starts in Syabrubesi, around 120 km north of Kathmandu. The drive on winding mountain roads takes about seven to eight hours by bus, a little less by jeep. No flight is needed, which is one reason Langtang is a popular first trek."]),
        ("Annapurna treks: via Pokhara", [
            "[Annapurna Base Camp](annapurna-base-camp-trek.html), [Poon Hill](ghorepani-poon-hill-trek.html) and [North Annapurna Base Camp](north-annapurna-base-camp-trek.html) start near Pokhara. From Kathmandu it's about 200 km by road, most of a day by tourist bus or six to seven hours by private car, or a flight of about half an hour. From Pokhara, a short drive takes you to the trailhead."]),
        ("Everest Base Camp: the Lukla flight", [
            "The [Everest Base Camp trek](everest-base-camp-trek.html) starts with a short mountain flight to Lukla. In the busy seasons, March to May and September to November, Lukla flights often leave from Ramechhap (Manthali) instead of Kathmandu. That means a drive of four to five hours, usually in the middle of the night, then a 20 to 25 minute flight.",
            "Lukla flights depend on clear weather and are often delayed. Keep one or two spare days at the end of your trip."]),
        ("Manaslu Circuit: a long drive", [
            "The [Manaslu Circuit](manaslu-circuit-trek.html) starts with a full day's drive from Kathmandu to Soti Khola or Machha Khola, usually seven to nine hours on rough roads. At the end, the trail joins the Annapurna Circuit, and you drive back from Besisahar."]),
        ("Pikey Peak: by road", [
            "[Pikey Peak](pikey-peak-trek.html) is reached by road from Kathmandu, so it gives you an Everest view without the Lukla flight."]),
        ("Trishuli River and Chitwan", [
            "The Trishuli is about 80 km west of Kathmandu along the Prithvi Highway, a 2.5 to 3 hour drive. It's on the way to both Pokhara and Chitwan National Park, so a [rafting day](trishuli-river-rafting-day-trip.html) fits neatly between a trek and a [safari](trishuli-rafting-chitwan-safari.html)."]),
     ],
     "trips": ["langtang", "abc", "ebc", "manaslu", "trishuli-day"],
     "faqs": [
        ("Which treks don't need a flight?", "Langtang Valley, Pikey Peak and the Manaslu Circuit start by road from Kathmandu. The Annapurna treks start near Pokhara, which you can reach by road or by a short flight."),
        ("Why do Lukla flights leave from Ramechhap?", "In the busy seasons, many Lukla flights are moved from Kathmandu to Ramechhap (Manthali) airport to reduce air traffic. It means a four to five hour drive before the flight."),
        ("How long is the drive from Kathmandu to Pokhara?", "About 200 km, most of a day by tourist bus or six to seven hours by private car. The flight takes about half an hour."),
     ],
     "sources": [("Lonely Planet: Getting around Nepal", "https://www.lonelyplanet.com/articles/getting-around-nepal"),
                 ("Places Nepal: Lukla flights via Ramechhap", "https://www.placesnepal.com/blog/lukla-flights-via-ramechhap-complete-guide-for-everest-trekkers")]},
]
