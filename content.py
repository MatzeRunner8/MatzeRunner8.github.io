# Texte der Webseite (englisch und deutsch). HTML ist erlaubt.
# Bilder: Pfade relativ zum Ordner Documents\Claude (Geschwisterordner der Projekte).
# Total Kopierer bekommt absichtlich keine Bildschirmfotos (sieht dem Original zu ähnlich).

SITE = {
    "en": {
        "lang_name": "English",
        "site_title": "justbox – free portable Windows tools",
        "site_meta": "Small, free and open-source Windows tools: application firewall, RAM disk, disk benchmark, "
                     "Time Machine-style backup, NVIDIA fan control, a two-pane file manager and a portable 2FA code manager.",
        "hero_h1": "Small Windows tools that do one job well.",
        "hero_p": "Free and open source. No telemetry, no ads, no account. "
                  "Most of them run portable – one file, settings right next to it. German and English.",
        "tools_h2": "The tools",
        "about_h2": "About",
        "about_p": "justbox is a one-person hobby project. Every tool started because I wanted it on my own PC – "
                   "small, fast and without anything phoning home. The source code of each tool is on "
                   "<a href=\"https://github.com/MatzeRunner8\">GitHub</a>; bug reports and ideas are welcome as issues there.",
        "kofi": "If a tool saves you time, you can buy me a coffee.",
        "kofi_btn": "Buy me a coffee",
        "nav_tools": "Tools",
        "more": "Details",
        "download": "Download",
        "source": "Source code",
        "features": "Features",
        "screens": "Screenshots",
        "install": "Download and installation",
        "req": "Requirements",
        "notes": "Good to know",
        "latest": "Latest version",
        "license": "MIT license",
        "free": "Free",
        "other_tools": "More tools",
        "footer": "All tools are free and open source (MIT; the portable 2FAuth build is AGPL-3.0 like the original). This site uses no cookies, no tracking and no external fonts.",
        "not_found": "Page not found",
        "not_found_p": "This page does not exist (any more).",
        "back_home": "To the overview",
        "skip": "Skip to content",
        "lang_switch": "Deutsch",
    },
    "de": {
        "lang_name": "Deutsch",
        "site_title": "justbox – kostenlose portable Windows-Tools",
        "site_meta": "Kleine, kostenlose und quelloffene Windows-Tools: Anwendungs-Firewall, RAM-Disk, Laufwerks-Benchmark, "
                     "Backup wie Time Machine, NVIDIA-Lüftersteuerung, ein Zweifenster-Dateimanager und ein portabler 2FA-Code-Manager.",
        "hero_h1": "Kleine Windows-Tools, die eine Sache gut machen.",
        "hero_p": "Kostenlos und quelloffen. Keine Telemetrie, keine Werbung, kein Konto. "
                  "Die meisten laufen portabel – eine Datei, die Einstellungen gleich daneben. Deutsch und Englisch.",
        "tools_h2": "Die Tools",
        "about_h2": "Über justbox",
        "about_p": "justbox ist ein Ein-Personen-Hobbyprojekt. Jedes Tool ist entstanden, weil ich es auf meinem eigenen PC "
                   "haben wollte – klein, schnell und ohne heimliches Nach-Hause-Telefonieren. Den Quellcode jedes Tools gibt es auf "
                   "<a href=\"https://github.com/MatzeRunner8\">GitHub</a>; Fehlerberichte und Ideen gern als Issue dort.",
        "kofi": "Wenn dir ein Tool Zeit spart, kannst du mir einen Kaffee spendieren.",
        "kofi_btn": "Kaffee spendieren",
        "nav_tools": "Tools",
        "more": "Details",
        "download": "Herunterladen",
        "source": "Quellcode",
        "features": "Funktionen",
        "screens": "Bildschirmfotos",
        "install": "Download und Installation",
        "req": "Voraussetzungen",
        "notes": "Gut zu wissen",
        "latest": "Aktuelle Version",
        "license": "MIT-Lizenz",
        "free": "Kostenlos",
        "other_tools": "Weitere Tools",
        "footer": "Alle Tools sind kostenlos und quelloffen (MIT; die portable 2FAuth-Fassung steht wie das Original unter AGPL-3.0). Diese Seite verwendet keine Cookies, kein Tracking und keine fremden Schriften.",
        "not_found": "Seite nicht gefunden",
        "not_found_p": "Diese Seite gibt es nicht (mehr).",
        "back_home": "Zur Übersicht",
        "skip": "Zum Inhalt springen",
        "lang_switch": "English",
    },
}

SMARTSCREEN = {
    "en": "The files are not signed, so Windows SmartScreen warns on first start (“More info” → “Run anyway”).",
    "de": "Die Dateien sind nicht signiert, darum warnt Windows SmartScreen beim ersten Start („Weitere Informationen“ → „Trotzdem ausführen“).",
}

TOOLS = [
    # ------------------------------------------------------------------ SnitchBox
    {
        "slug": "snitchbox", "name": "SnitchBox", "repo": "SnitchBox", "version": "1.0.1 (Build 50)",
        "accent": "#e5484d", "icon": "SnitchBoxWin/src/SnitchBox/app.ico", "category": "SecurityApplication",
        "badges": {"en": ["Windows 10/11 x64", "Installer or single file", "12 languages"],
                   "de": ["Windows 10/11 x64", "Installer oder Einzeldatei", "12 Sprachen"]},
        "images": [
            {"en": "SnitchBoxWin/docs/screenshots/en/network-monitor.png", "de": "SnitchBoxWin/docs/screenshots/de/network-monitor.png",
             "alt": {"en": "SnitchBox Network Monitor: connections per program with state, server, port and data volume",
                     "de": "SnitchBox-Netzwerkmonitor: Verbindungen je Programm mit Zustand, Gegenstelle, Port und Datenmenge"},
             "cap": {"en": "Network Monitor: every connection per program", "de": "Netzwerkmonitor: alle Verbindungen je Programm"}},
            {"en": "SnitchBoxWin/docs/screenshots/en/alert.png", "de": "SnitchBoxWin/docs/screenshots/de/alert.png",
             "alt": {"en": "Alert window: a program wants to connect – signature checked by Windows, scope and lifetime of the decision",
                     "de": "Hinweisfenster: Ein Programm will eine Verbindung aufbauen – Signatur von Windows geprüft, Umfang und Dauer der Entscheidung"},
             "cap": {"en": "An alert for every new connection", "de": "Ein Hinweis bei jeder neuen Verbindung"}},
            {"en": "SnitchBoxWin/docs/screenshots/en/world-map.png", "de": "SnitchBoxWin/docs/screenshots/de/world-map.png",
             "alt": {"en": "Live world map of all servers per country", "de": "Live-Weltkarte aller Gegenstellen je Land"},
             "cap": {"en": "Live world map of all servers per country", "de": "Live-Weltkarte aller Gegenstellen je Land"}},
            {"en": "SnitchBoxWin/docs/screenshots/en/rules.png", "de": "SnitchBoxWin/docs/screenshots/de/rules.png",
             "alt": {"en": "Rule list grouped by type, denied rules in red", "de": "Regelliste nach Art gruppiert, verbotene Regeln in Rot"},
             "cap": {"en": "Rules grouped by type – denied ones in red", "de": "Regeln nach Art gruppiert – verbotene in Rot"}},
            {"en": "SnitchBoxWin/docs/screenshots/en/trace-route.png", "de": "SnitchBoxWin/docs/screenshots/de/trace-route.png",
             "alt": {"en": "All destinations of a program with country, hops and data volume, routes on the world map",
                     "de": "Alle Ziele eines Programms mit Land, Stationen und Datenmenge, Routen auf der Weltkarte"},
             "cap": {"en": "“Where does this program send to?” – all destinations at once",
                     "de": "„Wohin sendet dieses Programm?“ – alle Ziele auf einmal"}},
        ],
        "en": {
            "title": "SnitchBox – free application firewall for Windows",
            "short": "Application firewall in the spirit of Little Snitch",
            "tagline": "See which program connects where – and decide with one click.",
            "meta": "Free, open-source application firewall for Windows 10/11 in the spirit of Little Snitch: an alert for every "
                    "new connection, rules per program, network monitor with world map, 12 languages.",
            "intro": "SnitchBox holds every new connection a program tries to make, shows you who wants to reach which server "
                     "and lets you allow or deny it – once, for a while or for good. Think Little Snitch on the Mac, made for Windows.",
            "features": [
                "<strong>An alert for every new connection</strong> – the program with its signature checked by Windows, host name and port. "
                "Decide once, for a while or forever, for one port, domain, host or any connection.",
                "<strong>Rules per program</strong>: allow or deny, outgoing or incoming, hosts, domains, address ranges, ports, TCP/UDP and priorities.",
                "<strong>Profiles per network</strong> switch automatically, e.g. “Home” on your router and “On the go” everywhere else.",
                "<strong>Windows services one by one</strong>: services inside svchost.exe get rules of their own – block telemetry (DiagTrack), keep Windows Update.",
                "<strong>Network Monitor</strong>: every connection per program and server, data volume and current rate, history across restarts, search and a live world map.",
                "<strong>“Where does this program send to?”</strong> – traces all destinations of a program at once and draws the routes on the world map.",
                "<strong>Blocklists</strong> (.lsrules, hosts files, domain lists) with daily updates; import and export of .lsrules.",
                "<strong>Denying works at once</strong>: established connections that a new rule denies are cut (IPv4 and IPv6).",
                "<strong>“Block Internet” mode</strong>: one click cuts every program off the internet – even those with allow rules – while the local network (NAS, printer, smart home) keeps working.",
                "Tray icon, starts at sign-in without a UAC prompt, user interface in 12 languages.",
            ],
            "install": [
                "<strong><code>SnitchBox-Setup.exe</code></strong> – installer. Installs to <code>C:\\Program Files\\SnitchBox</code> and sets up "
                "the .NET Desktop Runtime 10 from Microsoft if it is missing. Unattended: <code>SnitchBox-Setup.exe /quiet</code>.",
                "<strong><code>SnitchBox.exe</code></strong> – a single file that needs the .NET Desktop Runtime 10.",
                "Both need administrator rights.",
            ],
            "req": ["Windows 10 or 11, x64", ".NET Desktop Runtime 10 (the installer sets it up)", "Administrator rights"],
            "notes": [
                "SnitchBox uses the open-source WinDivert driver. The filter works while SnitchBox runs; when it exits, traffic flows unfiltered.",
                "Not filtered: ICMP, traffic on the local machine, incoming UDP and incoming connections to ports no program listens on – the Windows Firewall handles those.",
                "Windows for ARM is not supported – for example UTM, Parallels or VMware Fusion on a Mac with Apple silicon, or Snapdragon PCs: the WinDivert driver exists only for x64.",
            ],
            "disclaimer": "Little Snitch is a trademark of Objective Development Software GmbH. SnitchBox is an independent project and not affiliated with it.",
        },
        "de": {
            "title": "SnitchBox – kostenlose Anwendungs-Firewall für Windows",
            "short": "Anwendungs-Firewall nach dem Vorbild von Little Snitch",
            "tagline": "Sehen, welches Programm wohin verbindet – und mit einem Klick entscheiden.",
            "meta": "Kostenlose, quelloffene Anwendungs-Firewall für Windows 10/11 nach dem Vorbild von Little Snitch: Hinweis bei jeder "
                    "neuen Verbindung, Regeln je Programm, Netzwerkmonitor mit Weltkarte, 12 Sprachen.",
            "intro": "SnitchBox hält jede neue Verbindung an, die ein Programm aufbauen will, zeigt dir, wer welchen Server erreichen möchte, "
                     "und lässt dich erlauben oder verbieten – einmal, für eine Weile oder dauerhaft. Wie Little Snitch auf dem Mac, nur für Windows.",
            "features": [
                "<strong>Ein Hinweis bei jeder neuen Verbindung</strong> – das Programm mit seiner von Windows geprüften Signatur, Hostname und Port. "
                "Entscheidung einmalig, für eine Weile oder für immer, für einen Port, eine Domain, einen Host oder jede Verbindung.",
                "<strong>Regeln je Programm</strong>: erlauben oder verbieten, ausgehend oder eingehend, Hosts, Domains, Adressbereiche, Ports, TCP/UDP und Prioritäten.",
                "<strong>Profile je Netzwerk</strong> wechseln von selbst, z. B. „Zuhause“ am eigenen Router und „Unterwegs“ überall sonst.",
                "<strong>Windows-Dienste einzeln</strong>: Dienste in svchost.exe bekommen eigene Regeln – Telemetrie (DiagTrack) sperren, Windows Update behalten.",
                "<strong>Netzwerkmonitor</strong>: jede Verbindung je Programm und Gegenstelle, Datenmenge und aktuelle Rate, Verlauf über Neustarts hinweg, Suche und Live-Weltkarte.",
                "<strong>„Wohin sendet dieses Programm?“</strong> – verfolgt alle Ziele eines Programms auf einmal und zeichnet die Routen auf die Weltkarte.",
                "<strong>Sperrlisten</strong> (.lsrules, hosts-Dateien, Domainlisten) mit täglicher Aktualisierung; Import und Export von .lsrules.",
                "<strong>Verbieten wirkt sofort</strong>: Bestehende Verbindungen, die eine neue Regel verbietet, werden getrennt (IPv4 und IPv6).",
                "<strong>Modus „Internet sperren“</strong>: Ein Klick trennt jedes Programm vom Internet – auch solche mit Erlauben-Regel –, das lokale Netz (NAS, Drucker, Smart Home) bleibt nutzbar.",
                "Symbol im Infobereich, Start bei der Anmeldung ohne UAC-Abfrage, Oberfläche in 12 Sprachen.",
            ],
            "install": [
                "<strong><code>SnitchBox-Setup.exe</code></strong> – Installer. Installiert nach <code>C:\\Program Files\\SnitchBox</code> und richtet "
                "die .NET Desktop Runtime 10 von Microsoft ein, falls sie fehlt. Ohne Fenster: <code>SnitchBox-Setup.exe /quiet</code>.",
                "<strong><code>SnitchBox.exe</code></strong> – eine einzelne Datei, braucht die .NET Desktop Runtime 10.",
                "Beide brauchen Administratorrechte.",
            ],
            "req": ["Windows 10 oder 11, x64", ".NET Desktop Runtime 10 (richtet der Installer ein)", "Administratorrechte"],
            "notes": [
                "SnitchBox nutzt den quelloffenen Treiber WinDivert. Der Filter wirkt, solange SnitchBox läuft; ist es beendet, fließt der Verkehr ungefiltert.",
                "Nicht gefiltert werden ICMP, Verkehr auf dem eigenen Rechner, eingehendes UDP und eingehende Verbindungen zu Ports, an denen kein Programm lauscht – darum kümmert sich die Windows-Firewall.",
                "Windows für ARM wird nicht unterstützt – etwa UTM, Parallels oder VMware Fusion auf einem Mac mit Apple-Chip oder PCs mit Snapdragon: Den Treiber WinDivert gibt es nur für x64.",
            ],
            "disclaimer": "Little Snitch ist eine Marke der Objective Development Software GmbH. SnitchBox ist ein unabhängiges Projekt ohne Verbindung dazu.",
        },
    },
    # ------------------------------------------------------------------ RamDiskBox
    {
        "slug": "ramdiskbox", "name": "RamDiskBox", "repo": "RamDiskBox", "version": "1.7.4",
        "accent": "#30a46c", "icon": "RAMDiskBox/src/gui/app.ico", "category": "UtilitiesApplication",
        "badges": {"en": ["Windows 10/11 x64", "Installer or portable", "German / English"],
                   "de": ["Windows 10/11 x64", "Installer oder portabel", "Deutsch / Englisch"]},
        "images": [
            {"en": "RAMDiskBox/docs/screenshots/main-dark-en.png", "de": "RAMDiskBox/docs/screenshots/main-dark-de.png",
             "alt": {"en": "RamDiskBox main window in dark mode: three RAM drives, two of them compressed",
                     "de": "RamDiskBox-Hauptfenster im dunklen Modus: drei RAM-Laufwerke, zwei davon komprimiert"},
             "cap": {"en": "Several RAM drives, compressed with zstd and LZ4", "de": "Mehrere RAM-Laufwerke, komprimiert mit zstd und LZ4"}},
            {"en": "RAMDiskBox/docs/screenshots/main-light-en.png", "de": "RAMDiskBox/docs/screenshots/main-light-de.png",
             "alt": {"en": "RamDiskBox main window in light mode", "de": "RamDiskBox-Hauptfenster im hellen Modus"},
             "cap": {"en": "Light mode follows Windows", "de": "Der helle Modus folgt Windows"}},
            {"en": "RAMDiskBox/docs/screenshots/drive-dark-en.png", "de": "RAMDiskBox/docs/screenshots/drive-dark-de.png",
             "alt": {"en": "Drive settings: size, label, image backup, options and compression",
                     "de": "Laufwerkseinstellungen: Größe, Bezeichnung, Abbild, Optionen und Komprimierung"},
             "cap": {"en": "Drive settings with image backup and compression", "de": "Laufwerkseinstellungen mit Abbild und Komprimierung"}},
            {"en": "RAMDiskBox/docs/screenshots/setup-en.png", "de": "RAMDiskBox/docs/screenshots/setup-de.png",
             "alt": {"en": "Setup: install for all users with Windows service, or just for me",
                     "de": "Setup: für alle Benutzer mit Windows-Dienst oder nur für mich"},
             "cap": {"en": "Setup: with Windows service or just for you", "de": "Setup: mit Windows-Dienst oder nur für dich"}},
        ],
        "en": {
            "title": "RamDiskBox – free RAM disk for Windows 10/11",
            "short": "RAM disk with compression and image backup",
            "tagline": "Turn part of your memory into a very fast drive.",
            "meta": "Free, open-source RAM disk for Windows 10/11 on WinFsp: dynamic memory, LZ4/zstd compression, image backup, "
                    "moves TEMP and browser caches, portable or as a Windows service.",
            "intro": "RamDiskBox turns part of your RAM into a drive – ideal for TEMP folders, browser caches, build output and scratch files. "
                     "If you want, the contents are kept in an image file and come back at the next start.",
            "features": [
                "<strong>Several RAM drives</strong> with free choice of letter, size and label; resize while mounted.",
                "<strong>Dynamic memory</strong>: RAM is only used once data is stored and released immediately on delete.",
                "<strong>Compression in memory</strong>: LZ4, LZ4 HC or zstd, switchable while mounted – text needs 86 to 95 % less RAM.",
                "<strong>Image backup</strong>: load on mount, save on unmount, at shutdown and every few minutes; compressed, with checksums, replaced atomically.",
                "<strong>Relocate caches</strong>: moves browser caches (Chrome, Edge, Firefox, Brave, Opera, Vivaldi and more) and apps such as VS Code, Discord or Steam to the RAM drive. TEMP/TMP can be redirected too.",
                "<strong>Portable or as a Windows service</strong> – with the service, drives are there before sign-in and for all users, and network shares on them come back after a restart.",
                "<strong>NTFS-compatible</strong>: permissions, alternate data streams, junctions and symbolic links.",
                "Statistics, tray icon with a warning when a drive is almost full, autostart and the command line tool <code>rdbctl</code>.",
                "No telemetry, no update checks, no network access.",
            ],
            "install": [
                "<strong><code>RamDiskBox-…-Setup.exe</code></strong> – for all users with Windows service (recommended, administrator rights) "
                "or just for you without service. Unattended: <code>/quiet</code>, for the current user only <code>/quiet /user</code>.",
                "<strong><code>RamDiskBox-…-portable.zip</code></strong> – unzip and run; everything stays in the folder.",
            ],
            "req": ["Windows 10 or 11, x64", "<a href=\"https://winfsp.dev\">WinFsp</a> 2.x (free, open source)"],
            "notes": [
                "About 1.2 GB/s write and 2.5–3 GB/s read for a 256 MB file, on par with WinFsp’s own reference RAM disk.",
                "Without an image file the contents are gone after unmount, sign-out or shutdown – that is the nature of a RAM disk.",
            ],
            "disclaimer": "",
        },
        "de": {
            "title": "RamDiskBox – kostenlose RAM-Disk für Windows 10/11",
            "short": "RAM-Disk mit Komprimierung und Abbild-Sicherung",
            "tagline": "Ein Teil des Arbeitsspeichers wird zum sehr schnellen Laufwerk.",
            "meta": "Kostenlose, quelloffene RAM-Disk für Windows 10/11 auf Basis von WinFsp: dynamischer Speicher, LZ4/zstd-Komprimierung, "
                    "Abbild-Sicherung, verlagert TEMP und Browser-Caches, portabel oder als Windows-Dienst.",
            "intro": "RamDiskBox macht aus einem Teil des Arbeitsspeichers ein Laufwerk – ideal für TEMP-Ordner, Browser-Caches, Build-Ausgaben und "
                     "Arbeitsdateien. Auf Wunsch landet der Inhalt in einer Abbilddatei und ist beim nächsten Start wieder da.",
            "features": [
                "<strong>Mehrere RAM-Laufwerke</strong> mit frei wählbarem Buchstaben, Größe und Bezeichnung; Größe im laufenden Betrieb änderbar.",
                "<strong>Dynamischer Speicher</strong>: RAM wird erst belegt, wenn Daten darauf liegen, und beim Löschen sofort freigegeben.",
                "<strong>Komprimierung im Speicher</strong>: LZ4, LZ4 HC oder zstd, im laufenden Betrieb umschaltbar – Text braucht 86 bis 95 % weniger RAM.",
                "<strong>Abbild-Sicherung</strong>: beim Einbinden laden, beim Trennen, beim Herunterfahren und alle paar Minuten speichern; komprimiert, mit Prüfsummen, atomar ersetzt.",
                "<strong>Caches verlagern</strong>: verschiebt Browser-Caches (Chrome, Edge, Firefox, Brave, Opera, Vivaldi u. a.) und Programme wie VS Code, Discord oder Steam auf das RAM-Laufwerk. Auch TEMP/TMP lässt sich umleiten.",
                "<strong>Portabel oder als Windows-Dienst</strong> – mit Dienst sind die Laufwerke schon vor der Anmeldung da, für alle Benutzer, und Netzwerkfreigaben darauf sind nach einem Neustart wieder da.",
                "<strong>NTFS-kompatibel</strong>: Berechtigungen, alternative Datenströme, Junctions und symbolische Links.",
                "Statistik, Symbol im Infobereich mit Warnung bei fast vollem Laufwerk, Autostart und das Befehlszeilenwerkzeug <code>rdbctl</code>.",
                "Keine Telemetrie, keine Update-Prüfung, kein Netzwerkzugriff.",
            ],
            "install": [
                "<strong><code>RamDiskBox-…-Setup.exe</code></strong> – für alle Benutzer mit Windows-Dienst (empfohlen, Administratorrechte) "
                "oder nur für dich ohne Dienst. Ohne Fenster: <code>/quiet</code>, nur für den aktuellen Benutzer <code>/quiet /user</code>.",
                "<strong><code>RamDiskBox-…-portable.zip</code></strong> – entpacken und starten; alles bleibt im Ordner.",
            ],
            "req": ["Windows 10 oder 11, x64", "<a href=\"https://winfsp.dev\">WinFsp</a> 2.x (kostenlos, quelloffen)"],
            "notes": [
                "Etwa 1,2 GB/s schreibend und 2,5–3 GB/s lesend bei einer 256-MB-Datei, gleichauf mit der Referenz-RAM-Disk von WinFsp.",
                "Ohne Abbilddatei ist der Inhalt nach Trennen, Abmelden oder Herunterfahren weg – so ist das bei einer RAM-Disk.",
            ],
            "disclaimer": "",
        },
    },
    # ------------------------------------------------------------------ DiskBenchBox
    {
        "slug": "diskbenchbox", "name": "DiskBenchBox", "repo": "DiskBenchBox", "version": "1.1.1",
        "accent": "#3e63dd", "icon": "DiskBenchBox/src/app.ico", "category": "UtilitiesApplication",
        "badges": {"en": ["Windows 10/11 x64", "Portable, one file", "German / English"],
                   "de": ["Windows 10/11 x64", "Portabel, eine Datei", "Deutsch / Englisch"]},
        "images": [
            {"en": "DiskBenchBox/docs/screenshots/main-light-en.png", "de": "DiskBenchBox/docs/screenshots/main-dark-de.png",
             "alt": {"en": "DiskBenchBox main window with results for four tests, read in blue and write in orange",
                     "de": "DiskBenchBox-Hauptfenster mit Ergebnissen für vier Tests, Lesen in Blau und Schreiben in Orange"},
             "cap": {"en": "Four tests, read and write, in MB/s, IOPS and response time", "de": "Vier Tests, Lesen und Schreiben, in MB/s, IOPS und Antwortzeit"}},
            {"en": "DiskBenchBox/docs/screenshots/main-dark-de.png", "de": "DiskBenchBox/docs/screenshots/main-light-en.png",
             "alt": {"en": "DiskBenchBox in dark mode with German user interface", "de": "DiskBenchBox im hellen Modus mit englischer Oberfläche"},
             "cap": {"en": "Dark mode (German user interface)", "de": "Heller Modus (englische Oberfläche)"}},
        ],
        "en": {
            "title": "DiskBenchBox – free portable disk benchmark for Windows",
            "short": "Disk benchmark for SSDs, NVMe, hard disks and USB",
            "tagline": "How fast is your drive really? Sequential and random, read and write.",
            "meta": "Free, open-source disk benchmark for Windows 10/11: sequential and random read/write speed of SSDs, NVMe, "
                    "hard disks, USB drives and RAM disks. One portable file, no internet access.",
            "intro": "DiskBenchBox measures how fast a drive reads and writes – sequentially and with small random blocks, with one or many "
                     "requests at the same time. It uses the well-known test names, so the results can be compared with other benchmarks.",
            "features": [
                "<strong>Four tests per run</strong>, each for reading and writing; every tile shows MB/s, IOPS and the average response time.",
                "<strong>Two profiles</strong>: default (SEQ1M Q8T1, SEQ1M Q1T1, RND4K Q32T1, RND4K Q1T1) and NVMe SSD (SEQ128K Q32T1, RND4K Q32T16).",
                "Test file from 64 MiB to 64 GiB, 1 to 9 runs, adjustable measuring time and pause, random data or zeros.",
                "<strong>Any drive or folder</strong> as target – SSD, NVMe, hard disk, USB stick, network drive, RAM disk.",
                "Measures the drive, not the memory: all access bypasses the Windows cache.",
                "Result as text (clipboard or file) or as a PNG image.",
                "<strong>Portable</strong>: a single <code>DiskBenchBox.exe</code>, settings in an INI file next to it.",
                "No internet connection, no update check, no statistics, no administrator rights.",
            ],
            "install": [
                "<strong><code>DiskBenchBox.exe</code></strong> – start it, done. The ZIP contains the same file plus the license.",
            ],
            "req": ["Windows 10 or 11, x64"],
            "notes": [
                "Write tests put load on the drive: a full run with 1 GiB, 3 runs and 5 seconds writes about 100 GB on a fast NVMe SSD.",
                "DiskBenchBox is an independent program with its own measuring engine; it contains no code from CrystalDiskMark or Microsoft DiskSpd. "
                "In a comparison on an NVMe SSD the throughput was within a few percent of DiskSpd.",
            ],
            "disclaimer": "",
        },
        "de": {
            "title": "DiskBenchBox – kostenloser portabler Laufwerks-Benchmark für Windows",
            "short": "Benchmark für SSDs, NVMe, Festplatten und USB",
            "tagline": "Wie schnell ist dein Laufwerk wirklich? Sequenziell und zufällig, lesen und schreiben.",
            "meta": "Kostenloser, quelloffener Laufwerks-Benchmark für Windows 10/11: sequenzielle und zufällige Lese- und Schreibgeschwindigkeit "
                    "von SSDs, NVMe, Festplatten, USB-Laufwerken und RAM-Disks. Eine portable Datei, kein Internetzugriff.",
            "intro": "DiskBenchBox misst, wie schnell ein Laufwerk liest und schreibt – sequenziell und mit kleinen zufälligen Blöcken, mit einer oder "
                     "vielen gleichzeitigen Anfragen. Die Tests tragen die üblichen Namen, so lassen sich die Ergebnisse mit anderen Benchmarks vergleichen.",
            "features": [
                "<strong>Vier Tests je Lauf</strong>, jeweils lesend und schreibend; jede Kachel zeigt MB/s, IOPS und die mittlere Antwortzeit.",
                "<strong>Zwei Profile</strong>: Standard (SEQ1M Q8T1, SEQ1M Q1T1, RND4K Q32T1, RND4K Q1T1) und NVMe-SSD (SEQ128K Q32T1, RND4K Q32T16).",
                "Testdatei von 64 MiB bis 64 GiB, 1 bis 9 Durchläufe, Messzeit und Pause einstellbar, Zufallsdaten oder Nullen.",
                "<strong>Jedes Laufwerk und jeder Ordner</strong> als Ziel – SSD, NVMe, Festplatte, USB-Stick, Netzlaufwerk, RAM-Disk.",
                "Gemessen wird das Laufwerk, nicht der Arbeitsspeicher: Alle Zugriffe gehen am Windows-Cache vorbei.",
                "Ergebnis als Text (Zwischenablage oder Datei) oder als PNG-Bild.",
                "<strong>Portabel</strong>: eine einzige <code>DiskBenchBox.exe</code>, Einstellungen in einer INI-Datei daneben.",
                "Keine Internetverbindung, keine Update-Prüfung, keine Statistik, keine Administratorrechte.",
            ],
            "install": [
                "<strong><code>DiskBenchBox.exe</code></strong> – starten, fertig. Die ZIP-Datei enthält dieselbe Datei und die Lizenz.",
            ],
            "req": ["Windows 10 oder 11, x64"],
            "notes": [
                "Schreibtests belasten das Laufwerk: Ein voller Lauf mit 1 GiB, 3 Durchläufen und 5 Sekunden schreibt auf einer schnellen NVMe-SSD etwa 100 GB.",
                "DiskBenchBox ist ein eigenständiges Programm mit eigener Messtechnik und enthält keinen Code aus CrystalDiskMark oder Microsoft DiskSpd. "
                "Im Vergleich auf einer NVMe-SSD lag der Durchsatz wenige Prozent neben DiskSpd.",
            ],
            "disclaimer": "",
        },
    },
    # ------------------------------------------------------------------ TimeBackupBox
    {
        "slug": "timebackupbox", "name": "TimeBackupBox", "repo": "TimeBackupBox", "version": "1.5.0 (Build 25)",
        "accent": "#8e4ec6", "icon": "TimeBackupBox/src/TimeBackupBox/app.ico", "category": "UtilitiesApplication", "thumb": 1,
        "badges": {"en": ["Windows 10/11 x64", "Installer or portable", "German / English"],
                   "de": ["Windows 10/11 x64", "Installer oder portabel", "Deutsch / Englisch"]},
        "images": [
            {"en": "TimeBackupBox/docs/screenshots/timetravel-dark-en.png", "de": "TimeBackupBox/docs/screenshots/timetravel-dark-de.png",
             "alt": {"en": "Time travel: a folder in today’s backup, earlier backups stacked behind it, a timeline on the right",
                     "de": "Zeitreise: ein Ordner im heutigen Backup, frühere Backups dahinter gestapelt, rechts eine Zeitleiste"},
             "cap": {"en": "Time travel through all backups", "de": "Zeitreise durch alle Backups"}},
            {"en": "TimeBackupBox/docs/screenshots/main-light-en.png", "de": "TimeBackupBox/docs/screenshots/main-light-de.png",
             "alt": {"en": "Main window: backup disk with oldest, latest and next backup, and the backed-up folders",
                     "de": "Hauptfenster: Backup-Laufwerk mit ältestem, letztem und nächstem Backup sowie den gesicherten Ordnern"},
             "cap": {"en": "Backup disk, schedule and folders at a glance", "de": "Backup-Laufwerk, Zeitplan und Ordner auf einen Blick"}},
        ],
        "en": {
            "title": "TimeBackupBox – Time Machine-style backup for Windows",
            "short": "Automatic backups with time travel, like Time Machine",
            "tagline": "Automatic backups you can travel back in time through.",
            "meta": "Free, open-source backup for Windows 10/11 modelled on Time Machine: hourly backups as plain folders with NTFS hard links, "
                    "time travel view, automatic thinning, external drive or network share.",
            "intro": "TimeBackupBox backs up your folders every hour, day or week to an external drive or a network share. Every backup is a complete "
                     "folder tree you can open in Explorer – unchanged files are NTFS hard links and take no extra space.",
            "features": [
                "<strong>Hourly, daily, weekly or manual</strong> backups, from the tray; also on battery if you want.",
                "<strong>Time travel</strong>: browse every backup like a folder and bring back files or folders – replace, keep both or keep the original.",
                "<strong>Thinning like Time Machine</strong>: hourly backups for 24 hours, daily for a month, weekly after that; when the disk is full the oldest backup goes.",
                "<strong>Space-saving</strong>: unchanged files are hard links, new files are compressed with Windows’ own compression and stay readable everywhere.",
                "Checks the space needed first, finds a USB drive again under a new letter, resumes interrupted backups.",
                "Sensible default exclusions (temp files, caches, recycle bin) plus your own folders, files or patterns.",
                "Optional BitLocker encryption of the backup drive.",
                "<strong>Alpha:</strong> backup of the whole C: drive from a shadow copy and a rescue USB stick that restores it onto an empty disk.",
            ],
            "install": [
                "<strong><code>TimeBackupBox-Setup.exe</code></strong> – installs for all users into <code>C:\\Program Files\\TimeBackupBox</code> "
                "and asks once for administrator rights (for the system backup service). Unattended: <code>/quiet</code>.",
                "<strong><code>TimeBackupBox.exe</code></strong> – runs portable, then without the system backup.",
            ],
            "req": ["Windows 10 or 11, x64", "An NTFS drive or a network share for the backups"],
            "notes": [
                "The system backup and the rescue drive are alpha: a full run in a virtual machine has passed, real PCs are still being tested. "
                "Keep a proven backup of your system as well. Backing up your folders is not affected.",
                "On exFAT or FAT32 drives every backup is a full copy, because those file systems have no hard links.",
            ],
            "disclaimer": "Time Machine is a trademark of Apple Inc. TimeBackupBox is an independent project and contains no Apple code.",
        },
        "de": {
            "title": "TimeBackupBox – Backup wie Time Machine für Windows",
            "short": "Automatische Backups mit Zeitreise, wie Time Machine",
            "tagline": "Automatische Backups, durch die du in der Zeit zurückreisen kannst.",
            "meta": "Kostenloses, quelloffenes Backup für Windows 10/11 nach dem Vorbild von Time Machine: stündliche Backups als normale Ordner mit "
                    "NTFS-Hardlinks, Zeitreise-Ansicht, automatisches Ausdünnen, externes Laufwerk oder Netzwerkfreigabe.",
            "intro": "TimeBackupBox sichert deine Ordner stündlich, täglich oder wöchentlich auf ein externes Laufwerk oder eine Netzwerkfreigabe. Jedes Backup "
                     "ist ein vollständiger Ordnerbaum, den du im Explorer öffnen kannst – unveränderte Dateien sind NTFS-Hardlinks und kosten keinen zusätzlichen Platz.",
            "features": [
                "<strong>Stündlich, täglich, wöchentlich oder von Hand</strong>, aus dem Infobereich; auf Wunsch auch im Akkubetrieb.",
                "<strong>Zeitreise</strong>: jedes Backup wie einen Ordner durchblättern und Dateien oder Ordner zurückholen – ersetzen, beide behalten oder Original behalten.",
                "<strong>Ausdünnen wie bei Time Machine</strong>: stündliche Backups für 24 Stunden, tägliche für einen Monat, danach wöchentliche; ist das Laufwerk voll, fällt das älteste weg.",
                "<strong>Platzsparend</strong>: unveränderte Dateien sind Hardlinks, neue Dateien werden mit der Windows-eigenen Komprimierung gespeichert und bleiben überall lesbar.",
                "Prüft vorher den Platzbedarf, findet ein USB-Laufwerk unter neuem Buchstaben wieder, setzt unterbrochene Backups fort.",
                "Sinnvolle Standard-Ausnahmen (Temp-Dateien, Caches, Papierkorb) plus eigene Ordner, Dateien oder Muster.",
                "Auf Wunsch BitLocker-Verschlüsselung des Backup-Laufwerks.",
                "<strong>Alpha:</strong> Sicherung des ganzen Laufwerks C: aus einer Schattenkopie und ein Rettungsstick, der sie auf eine leere Platte zurückspielt.",
            ],
            "install": [
                "<strong><code>TimeBackupBox-Setup.exe</code></strong> – installiert für alle Benutzer nach <code>C:\\Program Files\\TimeBackupBox</code> "
                "und fragt einmal nach Administratorrechten (für den Dienst der Systemsicherung). Ohne Fenster: <code>/quiet</code>.",
                "<strong><code>TimeBackupBox.exe</code></strong> – läuft portabel, dann ohne Systemsicherung.",
            ],
            "req": ["Windows 10 oder 11, x64", "Ein NTFS-Laufwerk oder eine Netzwerkfreigabe für die Backups"],
            "notes": [
                "Systemsicherung und Rettungsstick sind Alpha: Ein voller Durchlauf in einer virtuellen Maschine hat geklappt, echte PCs werden noch getestet. "
                "Behalte zusätzlich eine bewährte Sicherung deines Systems. Die Sicherung deiner Ordner betrifft das nicht.",
                "Auf exFAT- oder FAT32-Laufwerken ist jedes Backup eine volle Kopie, weil diese Dateisysteme keine Hardlinks kennen.",
            ],
            "disclaimer": "Time Machine ist eine Marke von Apple Inc. TimeBackupBox ist ein unabhängiges Projekt und enthält keinen Apple-Code.",
        },
    },
    # ------------------------------------------------------------------ GPUfanBox
    {
        "slug": "gpufanbox", "name": "GPUfanBox", "repo": "GPUfanBox", "version": "1.2.2",
        "accent": "#5a9e0f", "icon": "GPUfanBox/obj/app.ico", "category": "UtilitiesApplication",
        "badges": {"en": ["Windows 10/11 x64", "Installer or portable, 140 KB", "German / English"],
                   "de": ["Windows 10/11 x64", "Installer oder portabel, 140 KB", "Deutsch / Englisch"]},
        "images": [
            {"en": "GPUfanBox/docs/screenshot-dark.png", "de": "GPUfanBox/docs/screenshot-light.png",
             "alt": {"en": "GPUfanBox in dark mode: temperature, fan level and speed, mode switch, fan curve editor",
                     "de": "GPUfanBox im hellen Modus: Temperatur, Lüfterstufe und Drehzahl, Moduswahl, Lüfterkurve"},
             "cap": {"en": "Fan curve editor with live temperature", "de": "Lüfterkurve mit Live-Temperatur"}},
            {"en": "GPUfanBox/docs/screenshot-light.png", "de": "GPUfanBox/docs/screenshot-dark.png",
             "alt": {"en": "GPUfanBox in light mode with German user interface", "de": "GPUfanBox im dunklen Modus mit englischer Oberfläche"},
             "cap": {"en": "Light mode (German user interface)", "de": "Dunkler Modus (englische Oberfläche)"}},
        ],
        "en": {
            "title": "GPUfanBox – free NVIDIA GPU fan control for Windows",
            "short": "Fan control for NVIDIA GeForce cards",
            "tagline": "Fan curve, fixed speed or driver automatic – right from the tray.",
            "meta": "Tiny, free and open-source fan control for NVIDIA GeForce cards (GTX 16xx, RTX 20xx and newer) on Windows 10/11: "
                    "fan curve editor, fixed speed, GPU temperature in the tray, portable.",
            "intro": "GPUfanBox controls the fans of NVIDIA GeForce graphics cards: with your own fan curve, at a fixed speed or the way the driver does it. "
                     "One file of about 140 KB – nothing else to download, .NET Framework 4.8 is part of Windows.",
            "features": [
                "<strong>Automatic (driver)</strong> – the card’s default behaviour, including fan stop.",
                "<strong>Manual</strong> – a fixed speed (the driver minimum applies, e.g. 30 % on an RTX 3060).",
                "<strong>Fan curve</strong> (default) – drag points, double-click adds one, right-click deletes. Speeds up immediately, slows down gently with hysteresis.",
                "<strong>Tray icon with the GPU temperature</strong>; closing the window keeps the control running.",
                "Starts at sign-in without a UAC prompt, minimized to the tray.",
                "<strong>Safety</strong>: from 85 °C the fans always run at 100 %; on exit, shutdown or an error the driver takes over again.",
                "Light, dark or Windows theme, German or English, settings in an INI file next to the program.",
            ],
            "install": [
                "<strong><code>GPUfanBox-Setup.exe</code></strong> – installs to <code>C:\\Program Files\\GPUfanBox</code>, optionally with shortcuts and autostart. "
                "Unattended: <code>GPUfanBox-Setup.exe /quiet</code>.",
                "<strong><code>GPUfanBox.exe</code></strong> – portable, runs from any folder.",
                "Both need administrator rights, because the NVIDIA driver only lets administrators set the fan speed.",
            ],
            "req": ["Windows 10 or 11, x64", "NVIDIA GeForce GTX 16xx / RTX 20xx or newer with a current driver"],
            "notes": [
                "GPUfanBox talks to the driver through NVAPI, which is part of every NVIDIA driver. Tested with an RTX 3060.",
            ],
            "disclaimer": "NVIDIA and GeForce are trademarks of NVIDIA Corporation. GPUfanBox is an independent project.",
        },
        "de": {
            "title": "GPUfanBox – kostenlose Lüftersteuerung für NVIDIA-Grafikkarten",
            "short": "Lüftersteuerung für NVIDIA-GeForce-Karten",
            "tagline": "Lüfterkurve, feste Drehzahl oder Treiber-Automatik – direkt aus dem Infobereich.",
            "meta": "Winzige, kostenlose und quelloffene Lüftersteuerung für NVIDIA-GeForce-Karten (GTX 16xx, RTX 20xx und neuer) unter Windows 10/11: "
                    "Lüfterkurve, feste Drehzahl, GPU-Temperatur im Infobereich, portabel.",
            "intro": "GPUfanBox steuert die Lüfter von NVIDIA-GeForce-Grafikkarten: nach eigener Lüfterkurve, mit fester Drehzahl oder so, wie es der Treiber macht. "
                     "Eine Datei mit etwa 140 KB – sonst nichts herunterzuladen, .NET Framework 4.8 gehört zu Windows.",
            "features": [
                "<strong>Automatisch (Treiber)</strong> – das Standardverhalten der Karte, inklusive Lüfterstopp.",
                "<strong>Manuell</strong> – feste Drehzahl (es gilt das Treiber-Minimum, z. B. 30 % bei einer RTX 3060).",
                "<strong>Lüfterkurve</strong> (Standard) – Punkte ziehen, Doppelklick fügt einen hinzu, Rechtsklick löscht. Wird sofort schneller und sanft mit Hysterese langsamer.",
                "<strong>Symbol im Infobereich mit der GPU-Temperatur</strong>; Schließen des Fensters lässt die Steuerung weiterlaufen.",
                "Start bei der Anmeldung ohne UAC-Abfrage, minimiert in den Infobereich.",
                "<strong>Sicherheit</strong>: ab 85 °C laufen die Lüfter immer mit 100 %; beim Beenden, Herunterfahren oder einem Fehler übernimmt wieder der Treiber.",
                "Helles, dunkles oder Windows-Design, Deutsch oder Englisch, Einstellungen in einer INI-Datei neben dem Programm.",
            ],
            "install": [
                "<strong><code>GPUfanBox-Setup.exe</code></strong> – installiert nach <code>C:\\Program Files\\GPUfanBox</code>, wahlweise mit Verknüpfungen und Autostart. "
                "Ohne Fenster: <code>GPUfanBox-Setup.exe /quiet</code>.",
                "<strong><code>GPUfanBox.exe</code></strong> – portabel, läuft aus jedem Ordner.",
                "Beide brauchen Administratorrechte, weil der NVIDIA-Treiber nur Administratoren die Lüfterdrehzahl setzen lässt.",
            ],
            "req": ["Windows 10 oder 11, x64", "NVIDIA GeForce GTX 16xx / RTX 20xx oder neuer mit aktuellem Treiber"],
            "notes": [
                "GPUfanBox spricht über NVAPI mit dem Treiber; NVAPI gehört zu jedem NVIDIA-Treiber. Getestet mit einer RTX 3060.",
            ],
            "disclaimer": "NVIDIA und GeForce sind Marken der NVIDIA Corporation. GPUfanBox ist ein unabhängiges Projekt.",
        },
    },
    # ------------------------------------------------------------------ Total Kopierer (ohne Bildschirmfotos!)
    {
        "slug": "totalkopierer", "name": "Total Kopierer", "repo": "TotalKopierer", "version": "2.10",
        "accent": "#d97706", "icon": "TotalKopierer/src/app.ico", "category": "UtilitiesApplication",
        "badges": {"en": ["Windows x64", "Installer or portable", "12 languages"],
                   "de": ["Windows x64", "Installer oder portabel", "12 Sprachen"]},
        "images": [],
        "en": {
            "title": "Total Kopierer – free two-pane file manager for Windows",
            "short": "Two-pane file manager, keyboard first",
            "tagline": "Two panels, function keys, keyboard first – the classic way to manage files.",
            "meta": "Free, open-source two-pane file manager for Windows x64 in C++/Win32, operated like the classic orthodox file managers. "
                    "One EXE, no dependencies, archives, FTP, plugins, 12 languages.",
            "intro": "Total Kopierer is a two-pane file manager for people who like the keyboard: F5 copies, F6 moves, F7 creates a folder, F8 deletes. "
                     "If you know Total Commander, you will feel at home right away. One EXE written in C++/Win32, no dependencies.",
            "features": [
                "<strong>Classic operation</strong>: function keys, selection with the right mouse button or Insert/Space/Num +-*/, tabs, hotlist, history and command line.",
                "<strong>Archives as folders</strong>: read ZIP, 7z, RAR, TAR, TGZ, CAB, ISO and more; ZIP can also be written.",
                "<strong>FTP</strong> with saved connections (passwords protected by Windows DPAPI).",
                "<strong>Plugins</strong> in the established 64-bit format: packer (WCX), lister (WLX) and file system (WFX).",
                "Directory tree, quick view, thumbnails, synchronize folders, compare directories, multi-rename.",
                "Checksums (CRC32, MD5, SHA1, SHA256, SHA512), split and combine files, Base64/MIME.",
                "Built-in lister for text, hex and images; adjustable fonts, colours (light and dark) and data formats.",
                "<strong>12 languages</strong>: German, English, French, Spanish, Italian, Portuguese (Brazil), Dutch, Polish, Russian, Turkish, Chinese and Japanese.",
            ],
            "install": [
                "<strong><code>TotalKopierer-2.10-Setup.exe</code></strong> – installs for you or for all users, with Start menu entry and uninstaller. "
                "Unattended: <code>/S</code>, for all users <code>/S /allusers</code>.",
                "<strong><code>TotalKopierer.exe</code></strong> – portable: put it in any folder and start it. With a <code>TotalKopierer.ini</code> next to it, settings stay there too.",
            ],
            "req": ["Windows 10 or 11, x64"],
            "notes": [
                "Total Kopierer contains no files or graphics from Total Commander. If Total Commander is installed, its button bar icons are loaded from that installation at runtime.",
            ],
            "disclaimer": "Total Commander is a trademark of Christian Ghisler. Total Kopierer is an independent project and not affiliated with Christian Ghisler or Total Commander.",
        },
        "de": {
            "title": "Total Kopierer – kostenloser Zweifenster-Dateimanager für Windows",
            "short": "Zweifenster-Dateimanager für die Tastatur",
            "tagline": "Zwei Fenster, Funktionstasten, Tastatur zuerst – Dateien verwalten wie gewohnt.",
            "meta": "Kostenloser, quelloffener Zweifenster-Dateimanager für Windows x64 in C++/Win32, bedient wie die klassischen orthodoxen Dateimanager. "
                    "Eine EXE, keine Abhängigkeiten, Archive, FTP, Plugins, 12 Sprachen.",
            "intro": "Total Kopierer ist ein Zweifenster-Dateimanager für alle, die gern mit der Tastatur arbeiten: F5 kopiert, F6 verschiebt, F7 legt einen Ordner an, F8 löscht. "
                     "Wer Total Commander kennt, fühlt sich sofort zu Hause. Eine EXE in C++/Win32, keine Abhängigkeiten.",
            "features": [
                "<strong>Klassische Bedienung</strong>: Funktionstasten, Markieren mit der rechten Maustaste oder Einfg/Leertaste/Num +-*/, Tabs, Hotlist, Verlauf und Kommandozeile.",
                "<strong>Archive als Ordner</strong>: ZIP, 7z, RAR, TAR, TGZ, CAB, ISO u. a. lesen; ZIP auch schreiben.",
                "<strong>FTP</strong> mit gespeicherten Verbindungen (Passwörter per Windows-DPAPI geschützt).",
                "<strong>Plugins</strong> im bewährten 64-Bit-Format: Packer (WCX), Lister (WLX) und Dateisystem (WFX).",
                "Verzeichnisbaum, Schnellansicht, Miniaturansicht, Verzeichnisse synchronisieren und vergleichen, Mehrfach-Umbenennen.",
                "Prüfsummen (CRC32, MD5, SHA1, SHA256, SHA512), Dateien aufspalten und zusammenfügen, Base64/MIME.",
                "Eingebauter Lister für Text, Hex und Bilder; einstellbare Schriften, Farben (hell und dunkel) und Datenformate.",
                "<strong>12 Sprachen</strong>: Deutsch, Englisch, Französisch, Spanisch, Italienisch, Portugiesisch (Brasilien), Niederländisch, Polnisch, Russisch, Türkisch, Chinesisch und Japanisch.",
            ],
            "install": [
                "<strong><code>TotalKopierer-2.10-Setup.exe</code></strong> – installiert für dich oder für alle Benutzer, mit Startmenü-Eintrag und Deinstallation. "
                "Ohne Fenster: <code>/S</code>, für alle Benutzer <code>/S /allusers</code>.",
                "<strong><code>TotalKopierer.exe</code></strong> – portabel: in einen beliebigen Ordner legen und starten. Mit einer <code>TotalKopierer.ini</code> daneben bleiben auch die Einstellungen dort.",
            ],
            "req": ["Windows 10 oder 11, x64"],
            "notes": [
                "Total Kopierer enthält keine Dateien oder Grafiken von Total Commander. Ist Total Commander installiert, werden dessen Buttonbar-Symbole zur Laufzeit aus dieser Installation geladen.",
            ],
            "disclaimer": "„Total Commander“ ist eine Marke von Christian Ghisler. Total Kopierer ist ein unabhängiges Projekt ohne Verbindung zu Christian Ghisler oder Total Commander.",
        },
    },
    # ------------------------------------------------------------------ MBusConfBox (ohne Bildschirmfotos)
    {
        "slug": "mbusconfbox", "name": "MBusConfBox", "repo": "MBusConfBox", "version": "1.4.0 (Build 6)",
        "accent": "#0f766e", "icon": "MBusConfBox/src/app.ico", "category": "UtilitiesApplication",
        "badges": {"en": ["Windows 10/11 x64", "Portable, one file", "German / English"],
                   "de": ["Windows 10/11 x64", "Portabel, eine Datei", "Deutsch / Englisch"]},
        "images": [],
        "keys": {"en": [("F5", "Read"), ("0–250", "Address"), ("254", "One meter"), ("2400", "Baud"), ("SIM", "Simulator"), ("CSV", "Excel")],
                 "de": [("F5", "Lesen"), ("0–250", "Adresse"), ("254", "Ein Zähler"), ("2400", "Baud"), ("SIM", "Simulator"), ("CSV", "Excel")]},
        "en": {
            "title": "MBusConfBox – read and configure M-Bus meters on Windows",
            "short": "Read and configure M-Bus meters",
            "tagline": "Heat, water, gas and electricity meters on the M-Bus – read, scan, configure.",
            "meta": "Free, open-source M-Bus tool for Windows 10/11 (EN 13757): read all records of heat, water, gas and electricity meters in plain text, "
                    "scan the bus, read a whole meter list on the due date or cyclically into a history file for Excel, change primary address, ID and baud rate, "
                    "find out why a meter is not found. Portable, German/English.",
            "intro": "MBusConfBox talks to M-Bus meters through a level converter (M-Bus master) or an optical probe. It reads all records in plain text, "
                     "finds the devices on the bus and changes their settings – one small portable program, no installation.",
            "features": [
                "<strong>Read</strong> all records: quantity, value, unit, function, storage, tariff and subunit, plus the raw bytes; multi-telegram replies; copy or save as CSV.",
                "<strong>Scan the bus</strong> for primary addresses 0–250 or secondary addresses with wildcards, optionally one manufacturer only; find the baud rate of a meter (300 to 38400 baud).",
                "<strong>Meter list</strong> for due-date readings: name, location, address and baud rate of your meters; <strong>Read all</strong> collects meter reading, due-date value, due date and status of every meter in one table, saved as CSV for Excel.",
                "<strong>Read cyclically</strong> every 1 minute to 24 hours, on the full minute, quarter hour or hour: every reading is appended to a history file for Excel – e.g. to watch consumption or flow temperature over days. Rows wait while the file is open in Excel; nothing is lost.",
                "<strong>Change</strong> primary address, ID, manufacturer, version, medium and baud rate; SND_NKE, application reset, deselect.",
                "<strong>Write records</strong>, e.g. counter values of pulse adapters, with a preview of the telegram bytes; send your own telegrams.",
                "<strong>USB level converters</strong>: the port stays open, so Windows power saving does not switch off the bus voltage; one click (with administrator rights) turns off the adapter’s power saving for good.",
                "<strong>Adapters and drivers</strong>: shows COM ports and USB serial adapters (CP210x, FTDI, CH340, PL2303); a missing driver is installed via Windows Update after asking.",
                "<strong>Troubleshooting</strong> when the central unit does not find a meter: an assistant asks like the central unit and looks for the cause step by step – wrong baud rate, wrong or duplicate address, wrong manufacturer or medium in the secondary address, slow replies. Plus a line test without sending (interference, short circuit, overload), a connection test with error types and reply times, the baud rates on the bus, a remedy button and a diagnosis report.",
                "Built-in <strong>simulator</strong> with switchable faults to try everything without a meter; log of all bytes sent and received.",
                "<strong>Portable</strong>: one <code>MBusConfBox.exe</code>, settings, meter list and history in files next to it; no update check, no statistics.",
            ],
            "install": [
                "<strong><code>MBusConfBox.exe</code></strong> – start it, choose the COM port of your level converter, done. The ZIP contains the same file plus readme and license.",
            ],
            "req": ["Windows 10 or 11, x64", "An M-Bus level converter (e.g. USB M-Bus master) or an optical probe"],
            "notes": [
                "Not yet tested with real meters – so far only against the built-in simulator. Read first and compare before writing to important meters.",
                "Only the driver search goes online (via Windows Update), and only when you click it.",
            ],
            "disclaimer": "MBConf and Micro-Master are products of Relay GmbH. MBusConfBox is an independent project and not affiliated with Relay GmbH.",
        },
        "de": {
            "title": "MBusConfBox – M-Bus-Zähler unter Windows auslesen und einstellen",
            "short": "M-Bus-Zähler auslesen und einstellen",
            "tagline": "Wärme-, Wasser-, Gas- und Stromzähler am M-Bus – auslesen, suchen, einstellen.",
            "meta": "Kostenloses, quelloffenes M-Bus-Programm für Windows 10/11 (EN 13757): alle Datensätze von Wärme-, Wasser-, Gas- und Stromzählern im Klartext, "
                    "Bus durchsuchen, eine ganze Zählerliste zum Stichtag oder zyklisch in eine Verlaufsdatei für Excel auslesen, Primäradresse, Kennnummer und Baudrate ändern, "
                    "herausfinden, warum ein Zähler nicht gefunden wird. Portabel, Deutsch/Englisch.",
            "intro": "MBusConfBox spricht mit M-Bus-Zählern über einen Pegelwandler (M-Bus-Master) oder einen optischen Auslesekopf. Es liest alle Datensätze im Klartext, "
                     "findet die Geräte am Bus und ändert ihre Einstellungen – ein kleines portables Programm, keine Installation.",
            "features": [
                "<strong>Auslesen</strong>: alle Datensätze mit Größe, Wert, Einheit, Funktion, Speicher, Tarif und Untereinheit, dazu die Rohbytes; mehrteilige Antworten; kopieren oder als CSV speichern.",
                "<strong>Bus durchsuchen</strong> über Primäradressen 0–250 oder Sekundäradressen mit Platzhaltern, wahlweise nur ein Hersteller; die Baudrate eines Zählers finden (300 bis 38400 Baud).",
                "<strong>Zählerliste</strong> für die Stichtagsablesung: Name, Ort, Adresse und Baudrate der eigenen Zähler; <strong>Alle auslesen</strong> sammelt Zählerstand, Stichtagswert, Stichtag und Status aller Zähler in einer Tabelle, als CSV für Excel.",
                "<strong>Zyklisch auslesen</strong> alle 1 Minute bis 24 Stunden, zur vollen Minute, Viertelstunde oder Stunde: jede Ablesung kommt in eine Verlaufsdatei für Excel – z. B. um Verbrauch oder Vorlauftemperatur über Tage zu beobachten. Ist die Datei in Excel geöffnet, warten die Zeilen; es geht nichts verloren.",
                "<strong>Ändern</strong>: Primäradresse, Kennnummer, Hersteller, Version, Medium und Baudrate; SND_NKE, Application Reset, Auswahl aufheben.",
                "<strong>Datensätze schreiben</strong>, z. B. Zählerstände von Impulsadaptern, mit Vorschau der Telegrammbytes; eigene Telegramme senden.",
                "<strong>USB-Pegelwandler</strong>: Der Anschluss bleibt offen, damit der Windows-Energiesparmodus die Busspannung nicht abschaltet; ein Klick (mit Administratorrechten) schaltet das Energiesparen des Adapters dauerhaft ab.",
                "<strong>Adapter und Treiber</strong>: zeigt COM-Anschlüsse und USB-Seriell-Adapter (CP210x, FTDI, CH340, PL2303); ein fehlender Treiber wird nach Rückfrage über Windows Update installiert.",
                "<strong>Fehlersuche</strong>, wenn die Zentrale einen Zähler nicht findet: Ein Assistent fragt wie die Zentrale und sucht Schritt für Schritt die Ursache – falsche Baudrate, falsche oder doppelte Adresse, falscher Hersteller oder falsches Medium in der Sekundäradresse, langsame Antworten. Dazu ein Leitungstest ohne Senden (Störungen, Kurzschluss, Überlast), ein Verbindungstest mit Fehlerarten und Antwortzeiten, die Baudraten am Bus, ein Abhilfe-Knopf und ein Diagnosebericht.",
                "Eingebauter <strong>Simulator</strong> mit zuschaltbaren Fehlerbildern zum Ausprobieren ohne Zähler; Protokoll aller gesendeten und empfangenen Bytes.",
                "<strong>Portabel</strong>: eine <code>MBusConfBox.exe</code>, Einstellungen, Zählerliste und Verlauf in Dateien daneben; keine Update-Prüfung, keine Statistik.",
            ],
            "install": [
                "<strong><code>MBusConfBox.exe</code></strong> – starten, COM-Anschluss des Pegelwandlers wählen, fertig. Die ZIP-Datei enthält dieselbe Datei mit Anleitung und Lizenz.",
            ],
            "req": ["Windows 10 oder 11, x64", "Ein M-Bus-Pegelwandler (z. B. USB-M-Bus-Master) oder ein optischer Auslesekopf"],
            "notes": [
                "Mit echten Zählern noch nicht getestet – bisher nur mit dem eingebauten Simulator. Vor dem Schreiben bei wichtigen Zählern erst lesen und vergleichen.",
                "Ins Internet geht nur die Treibersuche (über Windows Update), und nur auf Knopfdruck.",
            ],
            "disclaimer": "MBConf und Micro-Master sind Produkte der Relay GmbH. MBusConfBox ist ein unabhängiges Projekt ohne Verbindung zur Relay GmbH.",
        },
    },
    # ------------------------------------------------------------------ 2FAuth portabel (Fork, AGPL wie das Original)
    {
        "slug": "2fauth", "name": "2FAuth portable", "short_name": "2FAuth", "repo": "2FAuth-portable", "version": "9.1.0+de.2",
        "accent": "#485fc7", "icon": "2FAuth-src/portable/docs/2fauth-icon.ico", "category": "SecurityApplication",
        "license": {"url": "https://www.gnu.org/licenses/agpl-3.0.html", "en": "AGPL-3.0 license", "de": "AGPL-3.0-Lizenz"},
        "badges": {"en": ["Windows 10/11 x64", "Portable ZIP, 49 MB", "German, English + 15 languages"],
                   "de": ["Windows 10/11 x64", "Portables ZIP, 49 MB", "Deutsch, Englisch + 15 Sprachen"]},
        "images": [
            {"en": "2FAuth-src/portable/docs/screenshot-accounts-en-dark.png", "de": "2FAuth-src/portable/docs/screenshot-accounts-de-dark.png",
             "alt": {"en": "2FAuth in dark mode: list of 2FA accounts with icons, search field, buttons New and Manage",
                     "de": "2FAuth im dunklen Modus: Liste der 2FA-Konten mit Symbolen, Suchfeld, Knöpfe Neu und Verwalten"},
             "cap": {"en": "Your 2FA accounts at a glance (example data)", "de": "Alle 2FA-Konten auf einen Blick (Beispieldaten)"}},
            {"en": "2FAuth-src/portable/docs/screenshot-otp-en-dark.png", "de": "2FAuth-src/portable/docs/screenshot-otp-de-dark.png",
             "alt": {"en": "One-time code of an account with countdown dots and the next code below",
                     "de": "Einmalcode eines Kontos mit Countdown-Punkten und dem nächsten Code darunter"},
             "cap": {"en": "One click shows the code – and the next one", "de": "Ein Klick zeigt den Code – und schon den nächsten"}},
            {"en": "2FAuth-src/portable/docs/screenshot-accounts-en-light.png", "de": "2FAuth-src/portable/docs/screenshot-accounts-de-light.png",
             "alt": {"en": "2FAuth in light mode with the same account list", "de": "2FAuth im hellen Modus mit derselben Kontenliste"},
             "cap": {"en": "Light mode", "de": "Heller Modus"}},
        ],
        "en": {
            "title": "2FAuth portable – 2FA code manager for Windows, local and portable",
            "short": "Portable 2FA code manager (TOTP)",
            "tagline": "Your two-factor codes on the PC – in the browser, but only on your own computer.",
            "meta": "Unofficial portable Windows build of the open-source 2FAuth: manage TOTP, HOTP and Steam 2FA accounts and get their codes locally, "
                    "encrypted, without outgoing connections. Unzip and start, no installation.",
            "intro": "2FAuth by Bubka manages two-factor accounts and shows their one-time codes – an alternative to the authenticator app on your phone. "
                     "This unofficial build turns it into a portable Windows program for one person: unzip, start <code>2FAuth.exe</code>, "
                     "and it opens in your browser at <code>localhost</code>. Nothing is installed, nothing goes to the internet.",
            "features": [
                "<strong>TOTP, HOTP and Steam</strong> codes with a preview of the next code; groups, favourites and search.",
                "<strong>Add accounts</strong> by scanning the QR code with the webcam, from an image file or by hand.",
                "<strong>Import</strong> from Google Authenticator, Aegis, 2FAS, Bitwarden or a list of otpauth links; export as JSON or otpauth list.",
                "<strong>Encrypted</strong>: the secrets are stored encrypted in the database; after the first account, registration is closed.",
                "<strong>No outgoing connections</strong>: update check and icon download are off, the QR scanner works entirely locally.",
                "<strong>Up to date</strong>: dependencies patched, no known vulnerabilities at release (the original lock file had 25).",
                "Tray icon: open, open the data folder, quit – quitting also stops the built-in server.",
                "Light or dark mode, German preset, 17 languages; the German translation was corrected in 110 places.",
            ],
            "install": [
                "<strong><code>2FAuth-9.1.0+de.2-portable-win-x64.zip</code></strong> – unzip to any folder, also on a USB stick, and start <code>2FAuth.exe</code>. "
                "The first start prepares the folder <code>Daten</code> (about 15 seconds), then your browser opens <code>http://localhost:8079</code>.",
                "Register your account – it becomes the administrator; after that, registration is closed.",
                "To update, replace everything except the folder <code>Daten</code>.",
            ],
            "req": ["Windows 10 or 11, x64", "A current browser (Edge, Chrome, Firefox)", ".NET Framework 4.8 (part of Windows)"],
            "notes": [
                "<strong>Back up the folder <code>Daten</code></strong>: it holds the database and the key <code>APP_KEY</code> that encrypts your secrets. "
                "Keep it safe as well – whoever has the folder has your accounts.",
                "Made for one person on one PC: the server only listens on 127.0.0.1, phones and other devices cannot reach it.",
                "Without an SMTP server no e-mails are sent, so “forgot password” does not work – remember your password.",
                "The passkey library used by 2FAuth is no longer maintained by its author – the same applies to the original.",
                "Changes compared to the original and the source code: <a href=\"https://github.com/MatzeRunner8/2FAuth-portable#readme\">README of the fork</a>. "
                "Please report problems with this build <a href=\"https://github.com/MatzeRunner8/2FAuth-portable/issues\">there</a>, not to the 2FAuth project.",
            ],
            "disclaimer": "2FAuth is a project by Bubka (github.com/Bubka/2FAuth) under the AGPL-3.0. This portable build is unofficial and not affiliated with the 2FAuth project.",
        },
        "de": {
            "title": "2FAuth portabel – 2FA-Code-Manager für Windows, lokal und portabel",
            "short": "Portabler 2FA-Code-Manager (TOTP)",
            "tagline": "Deine Zwei-Faktor-Codes am PC – im Browser, aber nur auf dem eigenen Rechner.",
            "meta": "Inoffizielle portable Windows-Fassung des quelloffenen 2FAuth: TOTP-, HOTP- und Steam-2FA-Konten verwalten und die Codes lokal erzeugen, "
                    "verschlüsselt, ohne Verbindungen nach außen. Entpacken und starten, keine Installation.",
            "intro": "2FAuth von Bubka verwaltet Zwei-Faktor-Konten und zeigt deren Einmalcodes an – eine Alternative zur Authenticator-App auf dem Handy. "
                     "Diese inoffizielle Fassung macht daraus ein portables Windows-Programm für eine Person: entpacken, <code>2FAuth.exe</code> starten, "
                     "und es öffnet sich im Browser unter <code>localhost</code>. Nichts wird installiert, nichts geht ins Internet.",
            "features": [
                "<strong>TOTP, HOTP und Steam</strong>: Codes mit Vorschau auf den nächsten Code; Gruppen, Favoriten und Suche.",
                "<strong>Konten hinzufügen</strong> per QR-Code über die Webcam, aus einer Bilddatei oder von Hand.",
                "<strong>Import</strong> aus Google Authenticator, Aegis, 2FAS, Bitwarden oder einer Liste von otpauth-Links; Export als JSON oder otpauth-Liste.",
                "<strong>Verschlüsselt</strong>: Die Geheimnisse liegen verschlüsselt in der Datenbank; nach dem ersten Konto ist die Registrierung zu.",
                "<strong>Keine Verbindungen nach außen</strong>: Update-Prüfung und Icon-Download sind aus, der QR-Scanner arbeitet komplett lokal.",
                "<strong>Aktuell</strong>: Abhängigkeiten aktualisiert, keine bekannten Lücken bei Veröffentlichung (die Lockdatei des Originals hatte 25).",
                "Symbol im Infobereich: öffnen, Datenordner öffnen, beenden – Beenden stoppt auch den eingebauten Server.",
                "Heller oder dunkler Modus, Deutsch voreingestellt, 17 Sprachen; die deutsche Übersetzung ist an 110 Stellen korrigiert.",
            ],
            "install": [
                "<strong><code>2FAuth-9.1.0+de.2-portable-win-x64.zip</code></strong> – in einen beliebigen Ordner entpacken, auch auf einen USB-Stick, und <code>2FAuth.exe</code> starten. "
                "Der erste Start legt den Ordner <code>Daten</code> an (etwa 15 Sekunden), dann öffnet der Browser <code>http://localhost:8079</code>.",
                "Eigenes Konto registrieren – es wird Administrator, danach ist die Registrierung geschlossen.",
                "Zum Aktualisieren alles außer dem Ordner <code>Daten</code> ersetzen.",
            ],
            "req": ["Windows 10 oder 11, x64", "Ein aktueller Browser (Edge, Chrome, Firefox)", ".NET Framework 4.8 (gehört zu Windows)"],
            "notes": [
                "<strong>Den Ordner <code>Daten</code> sichern</strong>: Er enthält die Datenbank und den Schlüssel <code>APP_KEY</code>, mit dem die Geheimnisse verschlüsselt sind. "
                "Ihn auch gut schützen – wer den Ordner hat, hat deine Konten.",
                "Gedacht für eine Person an einem PC: Der Server lauscht nur auf 127.0.0.1, Handy und andere Geräte kommen nicht heran.",
                "Ohne SMTP-Server gehen keine E-Mails raus, „Passwort vergessen“ funktioniert also nicht – das Passwort gut merken.",
                "Die Passkey-Bibliothek, die 2FAuth verwendet, wird von ihrem Autor nicht mehr gepflegt – das gilt genauso für das Original.",
                "Änderungen gegenüber dem Original und Quellcode: <a href=\"https://github.com/MatzeRunner8/2FAuth-portable/blob/jb-de/README.de.md\">README des Forks</a>. "
                "Probleme mit dieser Fassung bitte <a href=\"https://github.com/MatzeRunner8/2FAuth-portable/issues\">dort</a> melden, nicht beim 2FAuth-Projekt.",
            ],
            "disclaimer": "2FAuth ist ein Projekt von Bubka (github.com/Bubka/2FAuth) unter der AGPL-3.0. Diese portable Fassung ist inoffiziell und gehört nicht zum 2FAuth-Projekt.",
        },
    },
]
