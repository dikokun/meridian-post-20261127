# Slate for Friday 27 November 2026 — every story happened, or was first
# reported, on that day in some time zone. Core stories verified firsthand
# against live wires on 2026-11-28 (Reuters/AP/Xinhua/BBC); the rest is the
# wire consensus of the day, each with its named source.
# conf: OFFICIAL (an authority's own count/ruling/statement), REPORTED
# (carried by the named wire), ON RECORD (a named person said it),
# CLAIM (one side's account, labelled as such).

HEROES = [
    dict(n=1, place="WELLINGTON", region="OCEANIA", beat="ELECTION",
         scene="seats",
         headline="One Seat Short",
         deck="Final count: the coalition holds 65 of 130 seats, one short "
              "of the 66 that govern. Opportunity's seven MPs now hold "
              "the balance.",
         source="Electoral Commission · Reuters", conf="OFFICIAL",
         lon=174.8, lat=-41.3),
    dict(n=2, place="GULF OF OMAN", region="MIDDLE EAST", beat="IRAN WAR",
         scene="ship",
         headline="Blockade Runner Disabled",
         deck="Struck Thursday leaving Bandar Abbas, confirmed Friday: "
              "precision fire wrecked the Pacific Archer's propulsion. "
              "Her crew is unharmed.",
         source="US Central Command · AP", conf="OFFICIAL",
         lon=58.0, lat=24.5),
    dict(n=3, place="SHANGHAI", region="ASIA", beat="MARKETS",
         scene="chart",
         headline="Stocks Leap 4.2%",
         deck="China's CSI 300 posts its best day in two years as Beijing "
              "pledges its 'national team' will backstop the market. "
              "Chip stocks jump 19%, a record.",
         source="Reuters · Xinhua", conf="REPORTED",
         lon=121.5, lat=31.2),
]

MIDS = [
    dict(n=4, place="KYIV", region="EUROPE", beat="WAR", scene="drones",
         headline="155 Drones, One Night",
         deck="Russia's largest November salvo: 110 downed or jammed, "
              "hits at 27 sites cut power in six regions.",
         source="Ukrainian Air Force · Ukrinform", conf="REPORTED",
         lon=30.5, lat=50.4),
    dict(n=5, place="NEW YORK", region="AMERICAS", beat="MARKETS",
         scene="wallst",
         headline="Wall Street's Best Week",
         deck="The S&P 500 climbs 1.60% to 7,297.49 in a half-day "
              "session; tech leads a rebound from the correction.",
         source="NYSE close · CNBC", conf="REPORTED",
         lon=-74.0, lat=40.7),
    dict(n=6, place="MOMBASA", region="AFRICA", beat="JUSTICE",
         scene="scales",
         headline="Cult Leader Guilty",
         deck="Convicted of manslaughter over 123 followers who starved "
              "at Shakahola. He is already serving 200 years.",
         source="Mombasa court · Reuters", conf="OFFICIAL",
         lon=39.7, lat=-4.0),
    dict(n=7, place="LONDON", region="EUROPE", beat="CYBER",
         scene="padlock",
         headline="Benefit Sites Go Offline",
         deck="A cyber incident pulls DWP benefit and pension services "
              "down as a precaution.",
         source="DWP · BBC", conf="OFFICIAL",
         lon=-0.1, lat=51.5),
    dict(n=8, place="BERLIN", region="EUROPE", beat="BUDGET",
         scene="bundestag",
         headline="€556bn Budget Passes",
         deck="The Bundestag approves Germany's 2027 budget 317–260: "
              "€210bn of borrowing, defence near €140bn.",
         source="Bundestag · Euronews", conf="OFFICIAL",
         lon=13.4, lat=52.5),
    dict(n=9, place="BRUSSELS", region="EUROPE", beat="EU SUMMIT",
         scene="eustars",
         headline="Summit Ends, No Deal",
         deck="Talks on the €1.58tn budget break after midnight; Friday's "
              "session is cancelled. The Ukraine loan waits.",
         source="European Council · France 24", conf="OFFICIAL",
         lon=4.4, lat=50.8),
    dict(n=10, place="TOKYO", region="ASIA", beat="SPORT",
         scene="skater",
         headline="Skating Record: 114.81",
         deck="Ilia Malinin breaks Chen's short-programme world record "
              "at the NHK Trophy.",
         source="NHK Trophy · AFP", conf="OFFICIAL",
         lon=139.7, lat=35.7),
    dict(n=11, place="OSLO", region="EUROPE", beat="AVIATION",
         scene="plane",
         headline="Airline Goes Bankrupt",
         deck="Norse Atlantic files for bankruptcy and cancels its "
              "departures. Norway's long-haul experiment is over.",
         source="Company · CNBC", conf="OFFICIAL",
         lon=10.7, lat=59.9),
    dict(n=12, place="ENTEBBE", region="AFRICA", beat="HEALTH",
         scene="vial",
         headline="Ebola Vaccine Trial Opens",
         deck="Africa's first mRNA Ebola vaccine trial opens. DR Congo's "
              "outbreak has killed more than 5,700.",
         source="UVRI · Euronews", conf="OFFICIAL",
         lon=32.5, lat=0.05),
    dict(n=13, place="SEOUL", region="ASIA", beat="KOREAS",
         scene="boat",
         headline="Six Fishermen Sent Home",
         deck="Six North Koreans found drifting on a wooden boat chose "
              "to return, and were sent back over the sea border.",
         source="Unification Ministry · Yonhap", conf="OFFICIAL",
         lon=127.0, lat=37.6),
]

# Briefs: (n, place, region, headline, source, conf, stripe-conf)
BRIEFS = [
    (14, "GAZA", "MIDDLE EAST", "Hamas chief's son survives dawn strike", "Hamas · Reuters", "CLAIM"),
    (15, "HORMUZ", "MIDDLE EAST", "Iran says two tankers struck its mines", "IRGC · AP", "CLAIM"),
    (16, "TOKYO", "ASIA", "Inflation 2.9%; Nikkei +2.11%", "Japan Times · Reuters", "REPORTED"),
    (17, "MADRID", "EUROPE", "Campaign ends; Spain votes on Sunday", "Reuters · Politico", "REPORTED"),
    (18, "LUSAIL", "MIDDLE EAST", "Antonelli fastest in Qatar GP practice", "Sky Sports · Formula 1", "REPORTED"),
    (19, "MELBOURNE", "OCEANIA", "North Melbourne's AFLW three-peat, 44–18", "ABC · AFL", "REPORTED"),
    (20, "MARSEILLE", "EUROPE", "Fan violence: UEFA inquiry opens", "France 24 · AFP", "REPORTED"),
    (21, "EAST DARFUR", "AFRICA", "RSF raids kill 14 in Darfur, Kordofan", "Rights group · MEMO", "REPORTED"),
    (22, "WALLDORF", "EUROPE", "SAP weighs 10,000+ AI job cuts", "Bloomberg · CNBC", "REPORTED"),
    (23, "MADURAI", "ASIA", "Top court orders lamp lit on disputed hill", "Punjab Kesari · Vartha Bharati", "OFFICIAL"),
    (24, "PARIS", "EUROPE", "France slips into a technical recession", "INSEE · Euronews", "OFFICIAL"),
    (25, "CANARY ISLANDS", "EUROPE", "Eight dead on migrant boat; 100 rescued", "Salvamento · AFP", "REPORTED"),
    (26, "MEXICO CITY", "AMERICAS", "Sheinbaum protests US drug tip line", "Sheinbaum · Al Jazeera", "ON RECORD"),
    (27, "KYIV", "EUROPE", "Ukraine offers Black Sea ceasefire", "FM Sybiha · Al Jazeera", "ON RECORD"),
    (28, "NEW YORK", "WORLD", "Gold lifts off a 15-month low: $3,591", "CNBC · Quartz", "REPORTED"),
    (29, "NEW YORK", "AMERICAS", "Black Friday online sales hit $9.7bn", "Adobe Analytics", "REPORTED"),
    (30, "20+ COUNTRIES", "WORLD", "Amazon strikes open on Black Friday", "UNI Global · AP", "REPORTED"),
    (31, "CHRISTCHURCH", "OCEANIA", "NZ 246–5 on day one against India", "ESPNcricinfo", "REPORTED"),
    (32, "WASHINGTON", "AMERICAS", "Hackers breach US Air Force cloud", "Reuters", "REPORTED"),
    (33, "CUPERTINO", "AMERICAS", "OpenAI countersues Apple", "Court filing", "REPORTED"),
    (34, "SÃO PAULO", "AMERICAS", "Markets rally on new finance chief", "B3 · Reuters", "REPORTED"),
    (35, "TAIPEI", "ASIA", "Campaign ends; China sends warplanes", "CNA · Reuters", "REPORTED"),
    (36, "MANILA", "ASIA", "VP Duterte rules out resigning", "Inquirer · Al Jazeera", "ON RECORD"),
    (37, "HANOI", "ASIA", "CPTPP opens entry talks with 3 states", "MOFA · Nikkei", "OFFICIAL"),
    (38, "ISLAMABAD", "ASIA", "ADB approves $468m for farms and flood aid", "ADB", "OFFICIAL"),
    (39, "BEIRUT", "MIDDLE EAST", "Plan would keep UN peacekeepers on border", "UNIFIL · AP", "REPORTED"),
    (40, "JOHANNESBURG", "AFRICA", "Council elects Mashaba mayor", "SABC · News24", "REPORTED"),
    (41, "PLATEAU STATE", "AFRICA", "Gunmen kill at least 17 in villages", "Police · Reuters", "REPORTED"),
    (42, "BOGOR", "ASIA", "Search called off for 14 lost miners", "Rescuers · AFP", "OFFICIAL"),
    (43, "MARIANA TRENCH", "WORLD", "Deepest sea eruption found, 6.5 km down", "Study · Reuters", "REPORTED"),
    (44, "GENEVA", "WORLD", "WHO: measles is back, fight stalls", "WHO", "OFFICIAL"),
]

REGION_COUNTS = [("EUROPE", 11), ("ASIA", 10), ("AMERICAS", 6),
                 ("MIDDLE EAST", 5), ("AFRICA", 5), ("WORLD", 4),
                 ("OCEANIA", 3)]

STATS = [
    ("65 / 130", "NZ coalition seats — 66 govern"),
    ("+4.2%", "CSI 300: best day in two years"),
    ("155", "Russian drones fired at Ukraine"),
    ("7,297.49", "S&P 500 close, up 1.60%"),
    ("114.81", "Malinin's world-record score"),
    ("€556bn", "German 2027 budget, passed"),
]

TIMELINE = [
    ("01:59", "NZ final count"),
    ("06:24", "China stocks close"),
    ("12:43", "Malinin record"),
    ("13:53", "UK cyber incident"),
    ("15:30", "Bundestag budget"),
    ("17:57", "Kenya verdict"),
    ("19:36", "Canada Bill 21 ruling"),
]

KICKER = ("NZ coalition falls one seat short · US disables Iran blockade "
          "runner · China stocks leap 4.2%")

# DATE CHECK — big stories deliberately left out: they belong to other days.
DATE_CHECK = [
    ("Kuwait drone strike kills two Italians",
     "Thu 26 Nov — Thursday's strike; the summons was Friday's."),
    ("Thanksgiving storm cuts power to 961,000",
     "Thu 26 Nov — it struck on the holiday; Friday was clear-up."),
    ("Depardieu sent for trial, 2018 allegation",
     "Thu 26 Nov — the Paris court ordered it a day earlier."),
    ("Diesel tanker capsizes off Ibiza",
     "Thu 26 Nov — the tanker went over on Thursday."),
    ("Guinea-Bissau delays elections to 2028",
     "Thu 26 Nov — the junta announced it a day earlier."),
    ("UK net migration 77,000, lowest since 1997",
     "Thu 26 Nov — the ONS published the figures Thursday."),
    ("Cairo tanker-truck fire kills 31",
     "Wed 25 Nov — two days before this edition's day."),
    ("Estonia shuts Russia border crossings",
     "15 Nov — a fortnight old, however often reposted."),
]
