// gitprofile.config.js

const config = {
  github: {
    username: 'Felix-Helleckes', // Your GitHub org/user name. (Required)
  },
  projects: {
    github: {
      display: false,
      header: 'My personal Projects',
      mode: 'automatic',
      automatic: {
        sortBy: 'stars', // stars | updated
        limit: 4, // How many projects to display.
        exclude: {
          forks: false,
          projects: [],
        },
      },
    },
    hobby: {
      header: 'Apps I built & shipped',
      projects: [
        {
          title: 'Moto-Log — Motorcycle Logbook',
          description:
            'A 100% offline service logbook for motorcycles: maintenance entries, service intervals and running costs per bike. Free on iOS and Android, no account and no trackers. Built with Flutter, localised in five languages (DE/EN/NL/IT/FR).',
          imageUrl: '/projects/motolog.png',
          link: 'https://motologbuch.netlify.app/',
        },
        {
          title: 'Clickwheel — Classic Music Player',
          description:
            'An offline music player with a real click wheel that rotates by angle and clicks audibly, just like a classic MP3 player. No account, no streaming, no ads, no internet connection. Flutter, for iPhone and Android.',
          imageUrl: '/projects/clickwheel.png',
          link: 'https://clickwheel-app.pages.dev/',
        },
        {
          title: 'Mega Man: Advanced PET',
          description:
            'A fan-made mobile game inspired by Mega Man Battle Network: real-time 3x6 grid NetBattles, 200+ battle chips with fusion, co-op boss raids and a pedometer that charges your battle fuel while you walk. Flutter with an optional Supabase cloud layer — out on the App Store and Google Play.',
          imageUrl: '/projects/megaman-pet.png',
          link: 'https://mega-man-advanced-pet.vercel.app/',
        },
        {
          title: 'Dash & Slash — One-Thumb Roguelite',
          description:
            'A one-handed action roguelite: pull back to aim while time slows to 20%, release to catapult-dash through every enemy in your path, tap to parry. Five zones of procedurally generated rooms, seven bosses with three phases each, 60 hand-made trials, 46 relics and 16 synergies. All graphics and sound are generated in code. Flutter and Flame, for Android and iPhone.',
          imageUrl: '/projects/dash-and-slash.png',
          link: 'https://dash-and-slash.pages.dev/',
        },
        {
          title: 'Retrogram — ICQ-style Messenger',
          description:
            'WhatsApp and Telegram in one desktop app wearing the 2003 ICQ 5 interface: a separate chat window per contact, the original uh-oh sound and switchable skins. Electron, free for Windows, macOS and Linux.',
          imageUrl: '/projects/retrogram.png',
          link: 'https://icq-retrogram.pages.dev/',
        },
        {
          title: 'World Clock Live',
          description:
            'An LED world clock that runs as a live desktop wallpaper on Windows and macOS: 24 cities on a world map, 7-segment digits, automatic daylight-saving time, dark & light mode and near-zero CPU usage. Built with Electron, free with an optional Pro tier.',
          imageUrl: '/projects/worldclocklive.png',
          link: 'https://worldclocklive.pages.dev/',
        },
      ],
    },
    wow: {
      header: 'World of Warcraft Addons by Felix Helleckes',
      projects: [
        {
          title: 'Campfire by Felix — Camping for WoW Forever',
          description:
            'Opens at every campfire in WoW Forever: what your professions can place, reagents in bags and bank, where every blueprint drops, buff conflicts, one-click placing and a group camp plan. All 11 client languages.',
          imageUrl: '/projects/wow-campfire.png',
          link: 'https://www.curseforge.com/wow/addons/campfire-by-felix',
        },
        {
          title: 'Weekly by Felix — Raid Lockouts & Alts',
          description:
            'Every character, every lockout, every weekly in one window: Barrow Deeps, Hyjal and Onyxia lockouts with reset timers, the Dire Maul weekly, gold and rested XP across all alts. WoW Forever, and now Retail too.',
          imageUrl: '/projects/wow-weekly.png',
          link: 'https://www.curseforge.com/wow/addons/weekly-by-felix',
        },
        {
          title: 'Ready Room by Felix — Raid Prep',
          description:
            'Raid preparation for WoW Forever: a personal readiness checklist, a leader board that shows who is ready, role and raid-mark assignments and Onyxia tactics.',
          imageUrl: '/projects/wow-readyroom.png',
          link: 'https://www.curseforge.com/wow/addons/ready-room-by-felix',
        },
        {
          title: 'Tagline by Felix — Quest Mob Queue',
          description:
            'Stop fighting over quest mobs in WoW Forever: a first-come queue for the mob you are waiting on, synced between players, with one-click group invites.',
          imageUrl: '/projects/wow-tagline.png',
          link: 'https://www.curseforge.com/wow/addons/tagline-by-felix',
        },
        {
          title: 'Field of Honor by Felix — PvP Tracker',
          description:
            'PvP season tracker for WoW Forever: honor, Rank Points and the weekly cap, the 10-week Season Journey with Legacy Points, battleground win/loss and a weekly history.',
          imageUrl: '/projects/wow-fieldofhonor.png',
          link: 'https://www.curseforge.com/wow/addons/field-of-honor-by-felix',
        },
        {
          title: 'Greenhouse by Felix — Herb Seeds',
          description:
            'Herb seed tracker for WoW Forever: seeds on all characters, Greenhouse grow timers, a Seed Hybridizer log and crowd-sourced hybridize ratios shared between players.',
          imageUrl: '/projects/wow-greenhouse.png',
          link: 'https://www.curseforge.com/wow/addons/greenhouse-by-felix',
        },
        {
          title: 'HotsNDots by Felix — HoTs & DoTs on Nameplates',
          description:
            'Track only your own HoTs and DoTs: big countdowns on nameplates, movable timer bars, a pandemic highlight when refreshing loses nothing, arena bars and a profile per spec. A lightweight WeakAuras alternative that works in combat. Retail and WoW Forever.',
          imageUrl: '/projects/wow-hotsndots.png',
          link: 'https://www.curseforge.com/wow/addons/hotsndots',
        },
        {
          title: 'Quest Tracker Hider by Felix',
          description:
            'Hides the Blizzard quest and objective tracker for a clean screen: always, only in combat, or everywhere except dungeons and raids. Key binding, combat-safe, no libraries. Retail and WoW Forever.',
          imageUrl: '/projects/wow-questtrackerhider.png',
          link: 'https://www.curseforge.com/wow/addons/quest-tracker-hider',
        },
        {
          title: 'BagBarHider by Felix',
          description:
            'Hides the bag bar next to the micro menu for a minimal UI, or fades it in on mouseover. Key binding and minimap toggle. Retail and WoW Forever.',
          imageUrl: '/projects/wow-bagbarhider.png',
          link: 'https://www.curseforge.com/wow/addons/bagbarhider',
        },
        {
          title: 'Warbander by Felix — Warband Dashboard',
          description:
            'Great Vault, Mythic+ keystone, raid lockouts, item level, gold and every currency of all your Retail characters in one table, plus one-click Warband currency transfer, a transfer log and warband bank gold.',
          imageUrl: '/projects/wow-warbander.png',
          link: 'https://www.curseforge.com/wow/addons/warbander',
        },
        {
          title: 'VolumeBar by Felix — Volume Slider',
          description:
            'A small movable volume bar with one-click mute and mouse-wheel control, plus optional music, effects, ambience, dialog and encounter warning sliders and sound in the background. Retail and WoW Forever.',
          imageUrl: '/projects/wow-volumebar.png',
          link: 'https://www.curseforge.com/wow/addons/volumebar',
        },
        {
          title: 'Treasure Map by Felix — Chest & Crate Tracker',
          description:
            'Chest, crate and treasure tracker for WoW Forever: about 4,000 Armor Crate, Weapon Crate, Blood of Heroes and chest spawns on the world map and minimap, waypoints to the nearest one, shared with your guild.',
          imageUrl: '/projects/wow-treasuremap.png',
          link: 'https://www.curseforge.com/wow/addons/treasure-map-by-felix',
        },
        {
          title: 'Pet Squad by Felix — Rematch Alternative',
          description:
            'Pet battle team manager for Retail: imports Rematch team strings with their strategy notes, tamer auto-load, leveling queue, win/loss record per team, revive and bandage.',
          imageUrl: '/projects/wow-petsquad.png',
          link: 'https://www.curseforge.com/wow/addons/pet-squad-by-felix-rematch-alternative',
        },
        {
          title: 'Recipe Radar by Felix — Missing Recipes',
          description:
            'The recipes every profession of every alt is still missing, by expansion, with where to get them, a source filter and alt-aware recipe tooltips. All 11 languages.',
          imageUrl: '/projects/wow-reciperadar.png',
          link: 'https://www.curseforge.com/wow/addons/recipe-radar-by-felix-missing-recipes-where-to-get',
        },
        {
          title: 'Minimap Button Organizer by Felix',
          description:
            'Collects all minimap buttons in one window, in the order you drag them, and closes by itself after a few seconds. Retail and WoW Forever.',
          imageUrl: '/projects/wow-minimapbutton.png',
          link: 'https://www.curseforge.com/wow/addons/minimap-button-organizer-by-felix',
        },
        {
          title: 'LFG Filter by Felix — Clean Group Finder',
          description:
            'Hides service offers, "tank for unwanted" listings and gold sellers in the Group Finder and in chat with your own keyword lists. WoW Forever and Retail.',
          imageUrl: '/projects/wow-lfgfilter.png',
          link: 'https://www.curseforge.com/wow/addons/lfg-filter-by-felix',
        },
      ],
    },
    external: {
      header: 'Past permanent positions',
      projects: [
        {
          title: 'Bike24',
          description:
            'Automated a Supply Chain Management solution for Bike24 based on SAP S/4HANA. Also worked with their e-commerce platform and automated various user flows with Playwright and Locust for performance testing.',
          imageUrl: '/projects/bike24.png',
          link: 'https://www.bike24.de/',
        },
        {
          title: 'Peek & Cloppenburg Web Apps',
          description:
            'Peek & Cloppenburg is a German fashion retailer founded in 1869. With a large workforce there were many internal projects which we developed. I also worked in e-commerce development and automated many user flows with WebdriverIO and Locust.',
          imageUrl: '/projects/peek-cloppenburg.png',
          link: 'https://www.peek-cloppenburg.de/',
        },
        {
          title: 'KFW',
          description:
            'KfW, or Kreditanstalt für Wiederaufbau, is a German development bank. It is owned by the German government and provides loans and other financial services to businesses, governments, and individuals. KfW\'s main focus is on promoting economic development and social welfare in Germany',
          imageUrl: '/projects/kfw.png',
          link: 'https://www.kfw.de/kfw.de.html',
        },
        {
          title: 'Bega - The Good Light',
          description:
            'The bega connect gateway is a smart home gateway that supports Zigbee and DALI. It allows you to connect and control Zigbee and DALI devices with your smartphone or tablet.',
          imageUrl: '/projects/bega.jpg',
          link: 'https://connect.bega.com/en',
        },
        {
          title: 'Migros App',
          description:
            'Migros Genossenschaft is the largest Swiss retailer and one of the 40 largest retailers worldwide. Within the group, almost all relevant retail services are offered. With its restaurants, for example, Migros is one of the largest gastronomy companies in Switzerland. In addition to grocery stores, it also has DIY stores, electronics stores, sporting goods stores and furniture stores under its roof.',
          imageUrl: '/projects/migros.svg',
          link: 'https://grandcentrix.net/de/references/migros/',
        },
        {
          title: 'Leica Camera App',
          description:
            'The first almost 2 years at Grandcentrix I worked on the Leica camera app. I created a test concept for various cameras and a wide portfolio of Android and iOS versions. In addition, I managed the entire test process in Scrum, partly also with external service providers (personnel responsibility).',
          imageUrl: '/projects/leica.svg',
          link: 'https://grandcentrix.net/de/references/leica',
        },
      ],
    },
  },
  seo: {
    title: 'Felix Helleckes – Indie App Developer & QA Engineer (Cologne)',
    description: 'Felix Helleckes — indie app developer and senior QA automation engineer from Cologne. Apps: Clickwheel, Project P.E.T., Dash & Slash, Moto-Log, World Clock Live, Retrogram. World of Warcraft addons on CurseForge. Playwright, WebdriverIO, CI/CD.',
    imageURL: 'https://felix-helleckes.github.io/felix-helleckes.jpg',
  },
  social: {
    linkedin: 'felix-helleckes',
    //twitter: '',
    //mastodon: 'arifszn@mastodon.social',
    //facebook: '',
    //instagram: '',
    youtube: 'TheEfficientDev', // example: 'pewdiepie'
    //dribbble: '',
    //behance: '',
    medium: 'felix-helleckes',
    dev: 'felix-helleckes',
    stackoverflow: '15774380/felix-helleckes', // example: '1/jeff-atwood'
    //skype: '',
    //telegram: '',
    website: 'https://felix-helleckes.github.io/',
    email: 'f.helleckes@proton.me',
  },
  resume: {
    fileUrl: '', // Empty fileUrl will hide the `Download Resume` button.
  },
  skills: [
    'claude',
    'openclaw',
    'n8n Workflow Automation (json, javascript)',
    'Playwright',
    'Webdriver.io',
    'Selenium/Appium',
    'locust.io',
    'SAP S/4HANA Test Automation Tool',
    'Postman',
    'Jenkins CI/CD',
    'Docker',
    'Testrail',
    'Test Management in Scrum Workflow',
    'Testmo'
  ],
  experiences: [
      {
      company: 'Bike24',
      position: 'QA-Engineer',
      from: 'Nov 2023',
      to: 'Oct 2025',
      companyLink: 'https://www.bike24.de/',
    },
    {
      company: 'Peek & Cloppenburg (Fashion Digital)',
      position: 'Associate-Manager:Quality Assurance',
      from: 'Dec 2021',
      to: 'Oct 2023',
      companyLink: 'https://www.peek-cloppenburg.de/',
    },
    {
      company: 'Ampada',
      position: 'QA-Engineer',
      from: 'Feb 2021',
      to: 'Aug 2021',
      companyLink: 'https://grandcentrix.net/de/',
    },
    {
      company: 'Grandcentrix',
      position: 'QA-Tester',
      from: 'Feb 2018',
      to: 'Feb 2021',
      companyLink: 'https://grandcentrix.net/de/',
    },
  ],
  /* certifications: [
    {
      name: 'Lorem ipsum',
      body: 'Lorem ipsum dolor sit amet',
      year: 'March 2022',
      link: 'https://example.com'
    },
  ], */
  educations: [
    {
      institution: 'Hönne Berufskolleg Menden',
      degree: 'Fachabitur & Vocational Training',
      from: '2009',
      to: '2014',
    },
    // {
    //   institution: 'Institution Name',
    //   degree: 'Degree',
    //   from: '2012',
    //   to: '2014',
    // },
  ],

  // Display blog posts from your medium or dev account. (Optional)
  blog: {
    source: 'medium', // medium | dev
    username: 'felix-helleckes', // to hide blog section, keep it empty
    limit: 10, // How many posts to display. Max is 10.
  },
  googleAnalytics: {
    id: '', // Google Analytics removed (no tracking without consent). Keep empty.
  },
  // Track visitor interaction and behavior. https://www.hotjar.com
  hotjar: {
    id: '',
    snippetVersion: 6,
  },
  themeConfig: {
    defaultTheme: 'black',

    // Hides the switch in the navbar
    // Useful if you want to support a single color mode
    disableSwitch: false,

    // Should use the prefers-color-scheme media-query,
    // using user system preferences, instead of the hardcoded defaultTheme
    respectPrefersColorScheme: false,

    // Hide the ring in Profile picture
    hideAvatarRing: false,

    // Available themes. To remove any theme, exclude from here.
    themes: [
      'light',
      'black',
      'coffee',
      'lemonade',
      //'dracula',
      //'dark',
      // 'cupcake',
      // 'bumblebee',
      // 'emerald',
      // 'corporate',
      'synthwave',
      // 'retro',
      // 'cyberpunk',
      // 'valentine',
      // 'halloween',
      // 'garden',
      // 'forest',
      // 'aqua',
      // 'lofi',
      // 'pastel',
      // 'fantasy',
      // 'wireframe',
      // 'luxury', 
      // 'cmyk',
      // 'autumn',
      //'business',
      //'acid',
      //'night',
      //'winter',
      //'procyon',
    ],

    // Custom theme
    customTheme: {
      primary: '#fc055b',
      secondary: '#219aaf',
      accent: '#e8d03a',
      neutral: '#2A2730',
      'base-100': '#E3E3ED',
      '--rounded-box': '3rem',
      '--rounded-btn': '3rem',
    },
  },

  // Optional Footer. Supports plain text or HTML.
  footer: `Made with <a 
      class="text-primary" href="https://react.dev/"
      target="_blank"
      rel="noreferrer"
    >React.dev</a> and ❤️ · <a
      class="text-primary" href="https://zerodox.de/creator/reallifemitfelix/impressum"
      target="_blank"
      rel="noreferrer"
    >Impressum</a> · <a class="text-primary" href="/datenschutz/">Datenschutz</a>`,
};

export default config;
