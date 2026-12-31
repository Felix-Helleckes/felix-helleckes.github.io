#!/usr/bin/env python3
"""Generates static pages /apps/<slug>/ and /about/ for felix-helleckes.github.io.

Run from the repo root: python3 scripts/gen-app-pages.py
Pages are plain HTML in public/, so Google can read them without JavaScript.
"""
import html
import json
import os

BASE = "https://felix-helleckes.github.io"
PERSON_ID = BASE + "/#person"

APPS = [
    {
        "slug": "clickwheel", "name": "Clickwheel", "icon": "/projects/clickwheel.png",
        "tagline": "Offline music player with a real click wheel",
        "category": "MultimediaApplication", "os": "iOS, Android",
        "web": "https://clickwheel-app.pages.dev/",
        "stores": [("App Store", "https://apps.apple.com/app/id6809613029"),
                   ("Google Play", "https://play.google.com/store/apps/details?id=com.helleckes.clickwheel")],
        "intro": "Clickwheel turns your phone into a dedicated music player that you operate with a click wheel, the way MP3 players worked in the 2000s. It plays the files that are on your device: no account, no streaming, no ads.",
        "story": "I built Clickwheel because I missed listening to my own music without notifications, autoplay and a monthly bill. The wheel rotates by angle and clicks audibly, and you can try it right in the browser on the website before installing anything.",
        "features": ["Plays MP3, M4A/AAC, FLAC, WAV, AIFF, OGG and Opus from your device",
                     "Real click wheel: rotate to scroll, press the center to select",
                     "Works completely offline, the Android version has no internet permission",
                     "Folder view, playlists, tag manager and seven case colours",
                     "Free player, one-time purchase for the extras, no subscription"],
        "shots": ["https://clickwheel-app.pages.dev/shot-menu-en.png", "https://clickwheel-app.pages.dev/shot-musik-en.png",
                  "https://clickwheel-app.pages.dev/shot-einstellungen-en.png", "https://clickwheel-app.pages.dev/shot-farben-en.png"],
        "portrait": True,
        "faq": [
            ("Is Clickwheel a subscription?", "No. The player is free and has no ads. A one-time purchase of 4.99 € adds the tag manager, playlists and all seven case colours. Nothing renews or expires."),
            ("Can Clickwheel play Spotify or Apple Music tracks?", "No. Streaming catalogues are protected, so no third-party app can play them. Clickwheel plays music files you own that are stored on your phone."),
            ("Which audio formats does it support?", "MP3, M4A/AAC, FLAC, WAV, AIFF, OGG and Opus. Lossless files are played as they are, without re-encoding, equaliser or loudness adjustment."),
            ("Does Clickwheel collect data?", "No. There are no analytics, ads, accounts or servers. The Android release does not even hold the INTERNET permission."),
            ("Can I try the click wheel before installing?", "Yes. The website has a working click wheel you can turn in the browser."),
        ],
        "changelog": [
            ("1.2.0 (Google Play)", "Music ▸ Folders shows your collection as a folder tree in natural file-name order, with “Play all” including subfolders. Albums now come from the real album tag instead of the folder name. Optional tips under Settings. On iPhone, 1.2.0 is in App Store review; the current iOS version is 1.1.5."),
            ("Next update (in development)", "Import albums from ZIP files, for example Bandcamp downloads, and on iPhone share audio files straight to Clickwheel. A “Rate Clickwheel” entry in Settings."),
        ],
    },
    {
        "slug": "project-pet", "name": "Project P.E.T.", "icon": "/projects/megaman-pet.png",
        "tagline": "Walking RPG with real-time grid battles",
        "category": "GameApplication", "os": "iOS, Android, Windows, macOS",
        "web": "https://mega-man-advanced-pet.vercel.app/",
        "stores": [("App Store", "https://apps.apple.com/app/id6787106134"),
                   ("Google Play", "https://play.google.com/store/apps/details?id=com.megaman.advancedpet")],
        "intro": "Project P.E.T. is a fan-made walking RPG: your real-life steps charge the Cyber-Meter, and you spend it on real-time battles on a 3×6 grid. Free on phone and desktop.",
        "story": "It started as a personal tribute to the handheld games I grew up with and turned into my most played app, with thousands of downloads, a Discord community and online duels, co-op boss raids and tournaments.",
        "features": ["Real-time grid battles against viruses, bosses and other players",
                     "Your real steps charge the energy you need to battle",
                     "Hundreds of battle chips to collect and combine",
                     "Co-op boss raids, tournaments, missions and a live online hub",
                     "Cosmetic purchases only, no pay-to-win"],
        "shots": ["https://mega-man-advanced-pet.vercel.app/assets/web/screenshots/netbattle.jpg",
                  "https://mega-man-advanced-pet.vercel.app/assets/web/screenshots/the-square.jpg",
                  "https://mega-man-advanced-pet.vercel.app/assets/web/screenshots/coop-raid.jpg"],
        "portrait": True,
        "faq": [
            ("Is Project P.E.T. free?", "Yes. The game is free on iOS, Android, Windows and macOS. Purchases are cosmetic only, there is no pay-to-win."),
            ("How do my steps matter?", "Your real-life steps charge the Cyber-Meter. You spend that energy on real-time battles on a 3×6 grid."),
            ("Can I play with other people?", "Yes. There are online duels, co-op boss raids, tournaments and a live online hub, the Square, where players meet."),
            ("Is it an official game?", "No. Project P.E.T. is a fan-made game by an independent developer and is not affiliated with any publisher."),
        ],
        "changelog": [
            ("2.12.1 (December 2026)", "Roulette Cup: one tournament a day against real players, where a wheel gives both sides the same rule and chips before every round. A weekend tournament every Saturday, and friends can help rearrange your home if you allow it."),
            ("2.10.39", "Winter in the Square: snowfall, presents and a snowball fight with visible snowballs, a target ring and big splashes."),
            ("2.10.38", "The Square at Christmas: a tree that grows in seven stages and an advent wreath. On desktop, Ctrl opens the chip selection or fires the next chip."),
        ],
    },
    {
        "slug": "dash-and-slash", "name": "Dash & Slash", "icon": "/projects/dash-and-slash.png",
        "tagline": "One-thumb neon action roguelite",
        "category": "GameApplication", "os": "iOS, Android",
        "web": "https://dash-and-slash.pages.dev/",
        "stores": [("App Store", "https://apps.apple.com/app/id6822111804"),
                   ("Google Play", "https://play.google.com/store/apps/details?id=com.helleckes.dashandslash"),
                   ("Play in your browser", "https://dash-and-slash-play.pages.dev/")],
        "intro": "Pull back, aim in slow motion, release and slash through everything. Dash & Slash is a free one-thumb roguelite for Android and iPhone.",
        "story": "I wanted a real action game that works with one thumb on the train. Every sprite and every sound in Dash & Slash is generated in code, there are no bought assets.",
        "features": ["Drag and release to dash through enemies, tap to parry",
                     "Procedurally generated rooms across five zones, and you choose the next door",
                     "Seven bosses with three phases each and 14 kinds of enemies",
                     "46 relics, 16 synergies and 6 weapons to build your run",
                     "60 hand-made trials: short levels with three stars each",
                     "Save a run and continue it later, playable offline and in 31 languages",
                     "Free with optional rewarded ads and a VIP pass"],
        "shots": ["https://dash-and-slash.pages.dev/assets/shots/en_01_dash_zielen.jpg",
                  "https://dash-and-slash.pages.dev/assets/shots/en_02_synergien.jpg",
                  "https://dash-and-slash.pages.dev/assets/shots/en_03_boss.jpg",
                  "https://dash-and-slash.pages.dev/assets/shots/en_04_parade.jpg"],
        "portrait": True,
        "faq": [
            ("Is Dash & Slash free?", "Yes. The game is free on Android and iPhone. Rewarded ads are optional, and a VIP pass is available as a purchase."),
            ("Can I play without installing anything?", "Yes. A browser version runs at dash-and-slash-play.pages.dev, without the shop and without ads. It is a smaller, older edition: the trials, the doors and the new zones are in the app."),
            ("What is the daily challenge?", "Every day has one date-seeded run with a rotating weapon and one of twelve modifiers. Everyone who plays the app gets the same run, and your streak gives a growing bonus on the first run of the day."),
            ("Can I challenge a friend?", "Yes. In the browser version the share button creates a link with your score and the daily number. Your friend gets the same run and sees the score to beat."),
        ],
        "changelog": [
            ("2.0.0", "The biggest update so far: 60 trials, the fifth zone Storm Crown, 3 new bosses, 7 new enemies, a choice of doors between rooms, 12 new relics, 6 new synergies, 2 new weapons, ranks, weapon mastery, a bestiary, Ascension up to level 15, and runs that can be saved and continued."),
            ("1.5.0 (December 2026)", "The game is available in 31 languages."),
            ("1.4.0 (December 2026, iPhone)", "Weekly quests, an endless mode after the first win, Zone 4 Prism Vault from Ascension 1, 6 new relics, 2 new synergies, Game Center leaderboards with 19 achievements and cloud save."),
            ("Browser version (December 2026)", "Playable in the browser, with a share button and challenge links that start the same daily run for a friend."),
            ("1.1.0 (November 2026)", "Daily challenge, Ascension levels 1 to 10 unlocked by winning, and an exit safety net that carves a path when the door cannot be reached. The room generator was stress-tested over 48,000 rooms."),
        ],
    },
    {
        "slug": "brain-jog", "name": "Brain Jog", "icon": "/projects/brain-jog.png",
        "tagline": "Daily 60-second brain test",
        "category": "GameApplication", "os": "iOS, Android",
        "web": "https://felix-helleckes.github.io/humanscore/",
        "stores": [("App Store", "https://apps.apple.com/app/id6841642332"),
                   ("Google Play", "https://play.google.com/store/apps/details?id=com.helleckes.humanscore")],
        "intro": "Brain Jog is a daily brain test that takes 60 seconds: five quick challenges for reflexes, colour vision, timing, estimating and memory, and one score out of 1000. Everyone gets the same test each day.",
        "story": "I wanted a daily ritual like the word puzzles, but for the senses: short enough for the coffee break, and with a result you can compare with friends. It is available in 34 languages.",
        "features": ["Five tests: reflex, eye, timing, estimate and memory",
                     "Same daily test for everyone, so scores are comparable",
                     "Share your result as an image card",
                     "Streaks, best scores and statistics",
                     "No account; free with ads, Pro is a one-time purchase"],
        "shots": ["https://felix-helleckes.github.io/humanscore/img/s/en-home.jpg",
                  "https://felix-helleckes.github.io/humanscore/img/s/en-eye.jpg",
                  "https://felix-helleckes.github.io/humanscore/img/s/en-result.jpg"],
        "portrait": True,
        "faq": [
            ("Is Brain Jog free?", "Yes. The app is free with ads, shown with your consent where required. Brain Jog Pro is a one-time purchase that removes the ads, lifts the practice limit and unlocks all-time statistics. No subscription, no account."),
            ("Can I try it without installing anything?", "Yes. The reaction time test, the colour test and the memory test run for free in the browser, in English and German."),
            ("Does everyone get the same test?", "Yes. The daily test is the same for everyone, so scores out of 1000 can be compared with friends."),
            ("How do I challenge a friend?", "In the app, share your result as an image card. In the browser tests, share a challenge link: your friend sees the score to beat and, after the test, whether they won."),
        ],
        "changelog": [
            ("1.2.1 (December 2026)", "Share your result as an image card and challenge your friends to beat your score."),
            ("1.2 (December 2026)", "Brain Jog Pro as a one-time purchase: no ads, no practice limit, all-time statistics. The free version now shows ads, with your consent where required."),
            ("Web tests (December 2026)", "Reaction time, colour and memory tests as free browser pages, with challenge links that show a friend the score to beat."),
        ],
    },
    {
        "slug": "moto-log", "name": "Moto-Log", "icon": "/projects/motolog.png",
        "tagline": "Offline service logbook for motorcycles",
        "category": "UtilitiesApplication", "os": "iOS, Android",
        "web": "https://motologbuch.netlify.app/",
        "stores": [("App Store", "https://apps.apple.com/app/id6786716897"),
                   ("Google Play", "https://play.google.com/store/apps/details?id=com.motorrad.logbuch")],
        "intro": "Moto-Log keeps track of maintenance, service intervals and running costs for your motorcycles, completely offline.",
        "story": "Moto-Log is one place for oil changes, tyres and receipts that needs no account and never sends your data anywhere. It was the first app I released in both the App Store and Google Play.",
        "features": ["Maintenance entries with date, mileage and cost",
                     "Service intervals with reminders",
                     "Running costs per bike at a glance",
                     "No account, no trackers, data stays on your phone",
                     "Available in 32 languages"],
        "shots": ["https://motologbuch.netlify.app/og-image.png"],
        "portrait": False,
    },
    {
        "slug": "world-clock-live", "name": "World Clock Live", "icon": "/projects/worldclocklive.png",
        "tagline": "LED world clock and live wallpaper for Windows and Mac",
        "category": "UtilitiesApplication", "os": "Windows, macOS",
        "web": "https://worldclocklive.pages.dev/",
        "stores": [("Mac App Store", "https://apps.apple.com/app/id6811101383")],
        "intro": "World Clock Live is a free desktop world clock and live LED wallpaper for Windows and Mac, built for teams that work across time zones.",
        "story": "World Clock Live puts the cities you work with directly on your desktop in 7-segment LED digits, so you can see every time zone at a glance without opening an app.",
        "features": ["LED world clock as a live desktop wallpaper",
                     "Up to 24 cities with automatic daylight-saving time",
                     "Near-zero CPU usage",
                     "Windows setup, portable app, Microsoft Store and Mac App Store"],
        "shots": ["https://worldclocklive.pages.dev/img/youtube-worldclock-thumbnail.png"],
        "portrait": False,
    },
    {
        "slug": "retrogram", "name": "Retrogram", "icon": "/projects/retrogram.png",
        "tagline": "WhatsApp and Telegram in a retro desktop messenger",
        "category": "CommunicationApplication", "os": "Windows, macOS, Linux",
        "web": "https://icq-retrogram.pages.dev/",
        "stores": [("Mac App Store", "https://apps.apple.com/app/id6824973968"),
                   ("Microsoft Store", "https://apps.microsoft.com/detail/9NP6VGRMZ19V")],
        "intro": "Retrogram brings WhatsApp and Telegram into a desktop messenger in the style of the early 2000s, with a separate chat window per contact and switchable skins. Free.",
        "story": "Retrogram is a nostalgia project: the look and feel of a 2000s desktop messenger for the chats people use today.",
        "features": ["WhatsApp and Telegram in one app",
                     "A separate window for every conversation",
                     "Classic notification sound and three skins",
                     "Windows, macOS and Linux, free"],
        "shots": ["https://icq-retrogram.pages.dev/og.png"],
        "portrait": False,
    },
    {
        "slug": "broker-blitz", "name": "Broker Blitz", "icon": "/projects/broker-blitz.png",
        "tagline": "Stock market card game for 1 to 6 players",
        "category": "GameApplication", "os": "Android",
        "web": "https://broker-blitz.pages.dev/",
        "stores": [("Google Play", "https://play.google.com/store/apps/details?id=com.helleckes.brokerblitz")],
        "intro": "Broker Blitz is a stock market card game for 1 to 6 players: four stocks, one price board and cards that send prices up or through the floor. Play alone, with friends or against everyone in the daily market. It is free, with no ads and no purchases.",
        "story": "Stock exchange board games used to sit on the kitchen table. Broker Blitz brings that kind of game to the phone, newly designed with its own companies, cards and artwork, and short enough for a coffee break. You play with play money only: it does not offer trading in real securities and is not investment advice.",
        "features": ["Quick games against computer opponents in three strengths, even offline",
                     "Online with friends: open a room and send the link or the five-character code",
                     "Against real players with a rating and a leaderboard",
                     "Together on one phone, passed around the table",
                     "Daily market: the same cards for everyone, every day",
                     "Blitz takes about five minutes, the classic game about a quarter of an hour",
                     "In 22 languages; no ads, no in-app purchases, no account"],
        "shots": ["https://felix-helleckes.github.io/apps/broker-blitz/cards.jpg", "https://felix-helleckes.github.io/apps/broker-blitz/buy.jpg", "https://felix-helleckes.github.io/apps/broker-blitz/daily.jpg"],
        "portrait": True,
        "faq": [
            ("Is Broker Blitz free?", "Yes. There are no ads and no purchases. You only play with play money."),
            ("Is there an iPhone version?", "It is coming soon. Until then, Broker Blitz is available for Android on Google Play."),
            ("How many people can play?", "One to six. The computer takes the empty seats."),
            ("How does a turn work?", "Buy or sell shares, play one card that lifts one price and lowers others, then trade once more. Above 250 shareholders are paid the surplus, below 10 the stock crashes. Whoever is richest after the last card wins."),
        ],
        "changelog": [
            ("1.0.1 (December 2026)", "You can now sell all your shares after playing your card, even the ones you bought this turn."),
        ],
    },
]

CSS = """
:root{--bg:#f6f7f9;--card:#fff;--text:#16181d;--muted:#5b6270;--line:#e2e5ea;--accent:#0a66c2}
@media (prefers-color-scheme:dark){:root{--bg:#101216;--card:#181b21;--text:#eceef2;--muted:#a2a9b6;--line:#2a2f38;--accent:#5aa9ff}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
a{color:var(--accent)}.wrap{max-width:860px;margin:0 auto;padding:32px 16px 64px}
.crumbs{font-size:.9rem;color:var(--muted)}header.app{display:flex;gap:18px;align-items:center;margin:16px 0 8px}
header.app img{width:84px;height:84px;border-radius:20px}h1{font-size:2rem;line-height:1.2;margin:0}.sub{color:var(--muted);margin:.25rem 0 0}
.btns{display:flex;flex-wrap:wrap;gap:10px;margin:20px 0}.btn{display:inline-block;padding:10px 16px;border-radius:10px;border:1px solid var(--line);background:var(--card);text-decoration:none;font-weight:600}
.btn.primary{background:var(--accent);color:#fff;border-color:var(--accent)}
h2{font-size:1.3rem;margin:2rem 0 .5rem}h3{font-size:1.05rem;margin:1.2rem 0 .2rem}ul{padding-left:1.2rem}li{margin:.3rem 0}
.shots{display:flex;gap:12px;overflow-x:auto;padding:8px 0}.shots img{height:360px;border-radius:14px;border:1px solid var(--line)}
.shots.wide img{height:auto;width:100%;max-width:820px}
.more{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:10px}.more a{display:flex;gap:10px;align-items:center;padding:10px;border:1px solid var(--line);border-radius:12px;background:var(--card);text-decoration:none;color:var(--text)}
.more img{width:40px;height:40px;border-radius:10px}footer{margin-top:2.5rem;color:var(--muted);font-size:.9rem}
@media (max-width:520px){.shots img{height:260px}h1{font-size:1.6rem}}
"""

FOOT = """<footer><p>Made by <a href="/" rel="author">Felix Helleckes</a>, indie app developer from Cologne ·
<a href="/apps/">All apps</a> · <a href="/news/">App news by e-mail</a> · <a href="/about/">About</a> · <a href="https://github.com/Felix-Helleckes" rel="me">GitHub</a> ·
<a href="https://www.linkedin.com/in/felix-helleckes/" rel="me">LinkedIn</a></p>
<p><a href="https://zerodox.de/creator/reallifemitfelix/impressum">Impressum</a> · <a href="/datenschutz/">Datenschutz</a></p></footer>"""
CONSENT = '<script src="/consent-ga.js" data-ga="G-3JBR11V8QH" data-privacy="/datenschutz/" defer></script>'
AVATAR = "/felix-helleckes.jpg"


# Free guides and tools on the app websites, linked from the app pages (internal links help
# search engines find them).
GUIDES = {
    "clickwheel": [("Turn your phone into an MP3 player (no subscription)", "https://clickwheel-app.pages.dev/phone-as-mp3-player"),
                   ("Handy als MP3-Player nutzen (Deutsch)", "https://clickwheel-app.pages.dev/handy-als-mp3-player"),
                   ("Put music on your iPhone without iTunes", "https://clickwheel-app.pages.dev/iphone-music-without-itunes"),
                   ("Musik aufs iPhone ohne iTunes (Deutsch)", "https://clickwheel-app.pages.dev/musik-aufs-iphone-ohne-itunes"),
                   ("How to play FLAC on iPhone", "https://clickwheel-app.pages.dev/play-flac-on-iphone"),
                   ("FLAC auf dem iPhone abspielen (Deutsch)", "https://clickwheel-app.pages.dev/flac-auf-dem-iphone-abspielen")],
    "dash-and-slash": [("Play Dash & Slash free in your browser", "https://dash-and-slash-play.pages.dev/")],
    "brain-jog": [("Reaction time test: how fast are you?", "https://felix-helleckes.github.io/humanscore/reaction-time-test.html"),
                  ("Reaktionstest (Deutsch)", "https://felix-helleckes.github.io/humanscore/de/reaktionstest.html"),
                  ("Color test: find the different shade", "https://felix-helleckes.github.io/humanscore/color-test.html"),
                  ("Farbtest (Deutsch)", "https://felix-helleckes.github.io/humanscore/de/farbtest.html"),
                  ("Memory test: repeat the sequence", "https://felix-helleckes.github.io/humanscore/memory-test.html"),
                  ("Gedächtnistest (Deutsch)", "https://felix-helleckes.github.io/humanscore/de/gedaechtnistest.html")],
    "moto-log": [("Free maintenance check for your motorcycle", "https://motologbuch.netlify.app/check"),
                 ("How to winterize a motorcycle: 10-step checklist", "https://motologbuch.netlify.app/how-to-winterize-a-motorcycle"),
                 ("Motorcycle chain maintenance: clean, lube, adjust", "https://motologbuch.netlify.app/motorcycle-chain-maintenance"),
                 ("Motorrad einwintern: Checkliste (Deutsch)", "https://motologbuch.netlify.app/de/motorrad-einwintern"),
                 ("Motorradkette pflegen (Deutsch)", "https://motologbuch.netlify.app/de/motorrad-kette-pflegen"),
                 ("Serviceheft digital führen (Deutsch)", "https://motologbuch.netlify.app/de/serviceheft-digital")],
    "broker-blitz": [("A stock market game with kids: what they learn from it", "https://broker-blitz.pages.dev/stock-market-game-with-kids"),
                     ("Börsenspiel mit Kindern: was sie dabei lernen (Deutsch)", "https://broker-blitz.pages.dev/de/boersenspiel-mit-kindern")],
    "world-clock-live": [("World time zones and time differences", "https://worldclocklive.pages.dev/time/"),
                         ("New Year countdown in every time zone", "https://worldclocklive.pages.dev/new-year"),
                         ("Zeitverschiebung Deutschland (Deutsch)", "https://worldclocklive.pages.dev/time/zeitverschiebung-deutschland")],
    "retrogram": [("ICQ shut down: what happened and what to use now", "https://icq-retrogram.pages.dev/icq-shut-down"),
                  ("The ICQ uh-oh sound: where it came from", "https://icq-retrogram.pages.dev/icq-uh-oh-sound"),
                  ("ICQ abgeschaltet (Deutsch)", "https://icq-retrogram.pages.dev/icq-abgeschaltet"),
                  ("Der ICQ-Ton Uh-oh (Deutsch)", "https://icq-retrogram.pages.dev/icq-uh-oh-ton")],
}

def e(s):
    return html.escape(s, quote=True)


def head(title, desc, url, img, ld):
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta name="author" content="Felix Helleckes"><link rel="icon" href="/favicon.ico">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{img}"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style></head><body><div class="wrap">"""


def app_page(a):
    url = f"{BASE}/apps/{a['slug']}/"
    title = f"{a['name']} by Felix Helleckes – {a['tagline']}"
    desc = f"{a['intro']} An app by indie developer Felix Helleckes from Cologne."
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "SoftwareApplication", "name": a["name"], "url": a["web"], "applicationCategory": a["category"],
         "operatingSystem": a["os"], "description": a["intro"], "image": a["shots"][0],
         "author": {"@id": PERSON_ID}, "sameAs": [s[1] for s in a["stores"]]},
        {"@type": "Person", "@id": PERSON_ID, "name": "Felix Helleckes", "url": BASE + "/"},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Felix Helleckes", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Apps", "item": BASE + "/apps/"},
            {"@type": "ListItem", "position": 3, "name": a["name"], "item": url}]}]}
    if a.get("faq"):
        ld["@graph"].append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in a["faq"]]})
    out = [head(title, desc, url, a["shots"][0], ld)]
    out.append(f'<p class="crumbs"><a href="/">Felix Helleckes</a> › <a href="/apps/">Apps</a> › {e(a["name"])}</p>')
    out.append(f'<header class="app"><img src="{a["icon"]}" alt="{e(a["name"])} icon" width="84" height="84"><div>'
               f'<h1>{e(a["name"])}</h1><p class="sub">{e(a["tagline"])} · by Felix Helleckes</p></div></header>')
    out.append(f'<p>{e(a["intro"])}</p>')
    btns = [f'<a class="btn primary" href="{a["web"]}">Website</a>'] + [f'<a class="btn" href="{u}">{e(n)}</a>' for n, u in a["stores"]]
    out.append('<div class="btns">' + "".join(btns) + "</div>")
    out.append(f'<div class="shots{"" if a["portrait"] else " wide"}">' + "".join(
        f'<img src="{s}" alt="{e(a["name"])} screenshot {i+1}" loading="lazy">' for i, s in enumerate(a["shots"])) + "</div>")
    out.append("<h2>Why I built it</h2><p>" + e(a["story"]) + "</p>")
    out.append("<h2>Features</h2><ul>" + "".join(f"<li>{e(f)}</li>" for f in a["features"]) + "</ul>")
    if a.get("changelog"):
        out.append("<h2>What's new</h2><ul>" + "".join(f"<li><strong>{e(v)}</strong>: {e(t)}</li>" for v, t in a["changelog"]) + "</ul>")
    if a.get("faq"):
        out.append("<h2>Questions</h2>" + "".join(f"<h3>{e(q)}</h3><p>{e(t)}</p>" for q, t in a["faq"]))
    if GUIDES.get(a["slug"]):
        out.append("<h2>Free guides and tools</h2><ul>" + "".join(f'<li><a href="{u}">{e(t)}</a></li>' for t, u in GUIDES[a["slug"]]) + "</ul>")
    out.append("<h2>More apps by Felix Helleckes</h2><div class=\"more\">" + "".join(
        f'<a href="/apps/{o["slug"]}/"><img src="{o["icon"]}" alt="" width="40" height="40"><span>{e(o["name"])}</span></a>'
        for o in APPS if o is not a) + "</div>")
    out.append(FOOT.replace("/news/", "/news/?from=" + a["slug"]) + "</div>" + CONSENT + "\n</body></html>")
    return "\n".join(out)


SAME_AS = [
    "https://www.linkedin.com/in/felix-helleckes/",
    "https://github.com/Felix-Helleckes",
    "https://stackoverflow.com/users/15774380/felix-helleckes",
    "https://medium.com/@felix-helleckes",
    "https://dev.to/felix-helleckes",
    "https://hashnode.com/@felixhelleckes",
    "https://peerlist.io/felixhelleckes",
    "https://www.indiehackers.com/FelixausKoeln",
    "https://www.producthunt.com/@felix_helleckes",
    "https://felix-helleckes.itch.io",
    "https://alternativeto.net/user/felix-helleckes/",
    "https://www.crunchbase.com/person/felix-helleckes",
    "https://www.curseforge.com/members/felix_helleckes/projects",
    "https://buymeacoffee.com/felixhelleckes",
    "https://www.behance.net/felixhelleckes",
    "https://about.me/felixhelleckes",
    "https://www.pinterest.com/felixhelleckes/",
    "https://www.youtube.com/@TheEfficientDev",
    "https://apps.apple.com/de/developer/felix-helleckes/id6786716900",
    "https://play.google.com/store/apps/developer?id=Felix+Helleckes",
    "https://www.xing.com/profile/Felix_Helleckes"
]

FIND_ME = '<h2>Find me</h2><ul><li><a href="https://github.com/Felix-Helleckes" rel="me">GitHub</a></li><li><a href="https://www.linkedin.com/in/felix-helleckes/" rel="me">LinkedIn</a></li><li><a href="https://about.me/felixhelleckes" rel="me">about.me</a></li><li><a href="https://apps.apple.com/de/developer/felix-helleckes/id6786716900" rel="me">App Store developer page</a></li><li><a href="https://play.google.com/store/apps/developer?id=Felix+Helleckes" rel="me">Google Play developer page</a></li><li><a href="https://www.youtube.com/@TheEfficientDev" rel="me">YouTube: Felix Helleckes · The Efficient Dev</a></li><li>Writing: <a href="https://dev.to/felix-helleckes" rel="me">dev.to</a> · <a href="https://hashnode.com/@felixhelleckes" rel="me">Hashnode</a> · <a href="https://medium.com/@felix-helleckes" rel="me">Medium</a> · <a href="https://stackoverflow.com/users/15774380/felix-helleckes" rel="me">Stack Overflow</a></li><li>Indie maker: <a href="https://www.indiehackers.com/FelixausKoeln" rel="me">Indie Hackers</a> · <a href="https://www.producthunt.com/@felix_helleckes" rel="me">Product Hunt</a> · <a href="https://peerlist.io/felixhelleckes" rel="me">Peerlist</a> · <a href="https://felix-helleckes.itch.io" rel="me">itch.io</a> · <a href="https://alternativeto.net/user/felix-helleckes/" rel="me">AlternativeTo</a> · <a href="https://www.crunchbase.com/person/felix-helleckes" rel="me">Crunchbase</a></li><li>Design &amp; screenshots: <a href="https://www.behance.net/felixhelleckes" rel="me">Behance</a> · <a href="https://www.pinterest.com/felixhelleckes/" rel="me">Pinterest</a></li><li>WoW addons: <a href="https://www.curseforge.com/members/felix_helleckes/projects" rel="me">CurseForge</a></li><li>Support: <a href="https://buymeacoffee.com/felixhelleckes" rel="me">Buy Me a Coffee</a></li></ul>'


def about_page():
    url = BASE + "/about/"
    title = "About Felix Helleckes – Indie App Developer & Senior QA Engineer from Cologne"
    desc = ("Felix Helleckes is an indie app developer and senior QA automation engineer from Cologne, Germany. "
            "He builds Clickwheel, Project P.E.T., Dash & Slash, Moto-Log, World Clock Live, Retrogram and Broker Blitz.")
    ld = {"@context": "https://schema.org", "@type": "ProfilePage", "url": url, "mainEntity": {
        "@type": "Person", "@id": PERSON_ID, "name": "Felix Helleckes", "url": BASE + "/",
        "image": BASE + AVATAR, "jobTitle": ["Indie App Developer", "Senior QA Engineer"],
        "homeLocation": {"@type": "Place", "name": "Cologne, Germany"},
        "knowsAbout": ["Flutter", "Mobile apps", "Test automation", "Playwright", "Quality assurance", "Electron"],
        "sameAs": SAME_AS}}
    out = [head(title, desc, url, BASE + AVATAR, ld)]
    out.append('<p class="crumbs"><a href="/">Felix Helleckes</a> › About</p>')
    out.append(f'<header class="app"><img src="{AVATAR}" alt="Felix Helleckes" width="84" height="84" style="border-radius:50%">'
               '<div><h1>Felix Helleckes</h1><p class="sub">Indie app developer &amp; senior QA engineer · Cologne, Germany</p></div></header>')
    out.append("<p>I'm Felix Helleckes, a senior QA automation engineer with more than eight years of experience in web, mobile and IoT testing. "
               "In my spare time I build small, focused apps and ship them myself, from the first line of code to the store listing.</p>")
    out.append("<p>Most of my apps bring back a piece of 2000s technology in a modern form: a click-wheel music player, a walking RPG with grid battles, "
               "a retro desktop messenger and an LED world clock. I build mobile apps with Flutter and desktop apps with Electron.</p>")
    out.append("<h2>My apps</h2><div class=\"more\">" + "".join(
        f'<a href="/apps/{o["slug"]}/"><img src="{o["icon"]}" alt="" width="40" height="40"><span>{e(o["name"])}</span></a>' for o in APPS) + "</div>")
    out.append('<p><a href="/apps/"><strong>All apps by Felix Helleckes</strong></a>: every app with platforms, store links, current versions and my World of Warcraft addons on one page.</p>')
    out.append(FIND_ME)
    out.append(FOOT + "</div>" + CONSENT + "\n</body></html>")
    return "\n".join(out)


def main():
    root = os.path.join(os.path.dirname(__file__), "..", "public")
    for a in APPS:
        d = os.path.join(root, "apps", a["slug"])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(app_page(a))
    os.makedirs(os.path.join(root, "about"), exist_ok=True)
    with open(os.path.join(root, "about", "index.html"), "w", encoding="utf-8") as f:
        f.write(about_page())
    print("ok", len(APPS) + 1)


if __name__ == "__main__":
    main()
