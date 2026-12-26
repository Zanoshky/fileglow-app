#!/usr/bin/env python3
"""Builds the guide pages in docs/ from the bodies below. Run after any edit and commit docs/. Fails on any dash.

The look is the Zanoshky Standard, the same as the Fileglow app: docs/tokens.css is a copy of the house
tokens (never edit it here), docs/style.css the guide's own parts. Both are inlined into every page so no
stylesheet holds up the first paint. Every screenshot in docs/img is a real capture of the app."""
import re
from pathlib import Path

D = Path(__file__).parent / "docs"
REPO = "https://github.com/Zanoshky/fileglow-app"
PLAY = "https://play.google.com/store/apps/details?id=com.zanoshky.fileglow&amp;referrer=utm_source%3Dgithub%26utm_medium%3Dguide%26utm_campaign%3Dfileglow-2026-11"
MAIL = "support@zanoski.com"
SITE = "https://zanoshky.github.io/fileglow-app/"
HOME_TITLE = "Fileglow: file manager for Android"
HOME_DESC = "Fileglow is a private file manager for Android. It has no ads and never writes over your files. Free, with an optional Pro for network shares and cloud drives."
LD = """{
  "@context": "https://schema.org",
  "@type": "SoftwareApplication",
  "name": "Fileglow: File Manager",
  "operatingSystem": "Android 10 or later",
  "applicationCategory": "UtilitiesApplication",
  "description": "A private file manager for Android with no ads, no account and no tracking. It never writes over your files. Free, with an optional Pro for network shares, cloud drives and more.",
  "url": "https://play.google.com/store/apps/details?id=com.zanoshky.fileglow",
  "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR", "description": "Free to use. Pro and Insider are optional in-app purchases on Google Play."},
  "publisher": {"@type": "Person", "name": "Marko Zanoški", "url": "https://zanoski.com"}
}"""
PAGES_OUT = []
NAV = [("index.html", "Home"), ("guide.html", "Guide"), ("cookbook.html", "Cookbook"), ("runbook.html", "Runbook"), ("faq.html", "Questions"), ("report.html", "Report a bug")]

CSS = "\n".join((D / f).read_text() for f in ("tokens.css", "style.css"))
CSS = re.sub(r"/\*.*?\*/", "", CSS, flags=re.S)
CSS = re.sub(r"\s*\n\s*", "\n", CSS).strip()


def shot(img, alt, name, line, lazy=True):
    load = 'loading="lazy" decoding="async"' if lazy else 'fetchpriority="high"'
    stem = img.rsplit(".", 1)[0]
    # The jpg stays for the README on GitHub; pages pick a small webp, about half the bytes.
    src = f'srcset="img/{stem}-300.webp 300w, img/{stem}-540.webp 540w" sizes="(min-width: 840px) 260px, 45vw"'
    return (f'<figure><img src="img/{img}" {src} alt="{alt}" width="540" height="1200" {load}>'
            f'<figcaption>{name}<span>{line}</span></figcaption></figure>')



def page(name, title, desc, body):
    for bad in ("\u2014", "\u2013", " - "):
        if bad in body:
            raise SystemExit(f"{name}: dash {bad!r} in copy")
    home = name == "index.html"
    full = HOME_TITLE if home else f"{title} · Fileglow user guide"
    url = SITE if home else SITE + name
    ld = f'<script type="application/ld+json">{LD}</script>\n' if home else ""
    PAGES_OUT.append(name)
    nav = "".join(f'<a class="hide-s" href="{h}"{" aria-current=\"page\"" if h == name else ""}>{t}</a>' for h, t in NAV)
    foot = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == name else ""}>{t}</a>' for h, t in
                   [("index.html", "Home"), ("guide.html", "Guide"), ("faq.html", "Questions"), ("changelog.html", "What's new"),
                    ("whitepaper.html", "Whitepaper"), ("report.html", "Report a bug"), ("privacy.html", "Privacy"), ("terms.html", "Terms")])
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{full}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#f6f7f9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="website">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}img/home.jpg">
{ld}<link rel="icon" href="img/icon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/jetbrains-mono-bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/inter-regular.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar">
  <div class="wrap">
    <a class="brand" href="index.html"><img src="img/icon.svg" alt="" width="34" height="34"><span>Fileglow</span></a>
    <nav aria-label="Guide pages">{nav}<a class="key" href="{PLAY}">Get the app</a></nav>
  </div>
</header>
<main id="main" class="page">
  <div class="wrap">
{body}
  </div>
</main>
<footer>
  <div class="wrap">
    <span>Fileglow by <a href="https://zanoski.com">Marko Zanoski</a></span>
    <nav aria-label="Footer">{foot}</nav>
    <p class="lic">We share the guide text and images under CC BY 4.0. The Fileglow app itself is proprietary.</p>
  </div>
</footer>
</body>
</html>
"""
    (D / name).write_text(html)
    print(name)


HOME_ALT = "Fileglow Home in Black: internal storage 30% used with a coloured bar, tiles for Photos, Videos, Audio, Docs, Download and Apps, Recent pictures and Jumps, with Home, Files, Find and Settings in the bar at the foot."
FILES_ALT = "Files on Internal storage: a list of folders such as Alarms, Android, Audiobooks, DCIM, Documents, Download, Movies and Music, each with its size and date, and the Select and More keys in the header."
MENU_ALT = "The More sheet of a folder: App data, New folder, New text file, Select all, Sort photos into folders, Find duplicates, Mirror to a share, Pin to Home and Refresh."
SETTINGS_ALT = "Settings in the light look: a Look card with Look, Fine tune and Language, then a Files card with Home, Folders and Opening files, each row with a title and one short line."
LOOK_ALT = "The Look page: Follow the phone, Light, Dark and Black tiles with Dark chosen, the Match my launcher switch, and launcher looks such as Blue light and Hyper drawn as little file lists."
PRIVACY_ALT = "Privacy: red ban chips No ads, No tracking, No analytics, No crash reports, No error reports, No account and No AI, then All files access, Internet, Photo locations and Network state with the reason for each."
DELETE_ALT = "A sheet over the folder list in Light: Delete for good? DCIM will be gone, not in the trash. This cannot be undone. With Cancel and Delete."
TERMINAL_ALT = "Fileglow Home in a blue Phosphor terminal look: internal storage 1.87 GB free, the kind tiles, Recent and Jumps in glowing mono type, with lowercase labels in the bar."

page("index.html", "Home", HOME_DESC, f"""
    <p class="lbl">User guide</p>
    <h1>Fileglow</h1>
    <p class="lede">Fileglow is a private file manager for Android 10 and up, on phones and tablets. Privacy comes first, then reliability, then simplicity. It has no ads, no account and no tracking. It never writes over your files. Fileglow is a file manager by Marko Zanoški, so do not mix it up with other products of a similar name.</p>
    <p>The app is free. Pro is one optional payment on Google Play, 2.49 (1.99 in some countries), with no subscription. Pro unlocks the power tools such as network shares, cloud drives and the vault. Insider is optional, 0.99 a month, and Insider Lifetime is one payment of 19.99. Browsing, previews, copy and move with Undo, the trash and zip stay free.</p>
    <p><a class="key filled" href="{PLAY}">Get it on Google Play</a></p>
    <p>The <a href="cookbook.html">cookbook</a> has short recipes. The <a href="runbook.html">runbook</a> has fixes.</p>
    <div class="keys">
      <a class="key filled" href="guide.html">Read the guide</a>
      <a class="key tonal" href="report.html">Report a bug or ask for a feature</a>
    </div>
    <p><strong>Which version is this?</strong> The version on Google Play today is 1.73. This guide describes everything in 1.73, and everything in it is on Google Play. Versions 1.60 to 1.70 were tested first and reached Google Play with 1.68 and 1.71.</p>
    <p><strong>New in 1.73:</strong> The Details of a file show its history: moved, renamed, put in the trash, and when. Tap a line to open that change, then tap Undo. A line in History says how many days a file has left in the trash. When a file is gone, its page says when and why. History also lists files received over Wi-Fi transfer, folder mirrors, folders hidden from gallery apps, and the trash when it empties itself.</p>
    <p><strong>New in 1.72:</strong> History shows what you moved, copied, renamed, zipped, sorted or deleted, one line for each change. Tap a line, then tap Undo. It works days later and after a restart. Open History from the Tools tab or from the More menu of a folder. Short messages at the bottom of a page no longer sit under the gesture line.</p>
    <p><strong>New in 1.71:</strong> You pair App data with number keys right in the notification. Open the notification and tap the six digits on its number keys. Prefer a keyboard? Tap Use the keyboard. If the keyboard does not react in the notification, use the number keys. The keys also read well on phones that paint notifications dark in light mode. The Language page stays visible after you pick a language. On the Connection page, long rows wrap to as many lines as they need, and the cards keep a gap between them.</p>
    <p><strong>New in 1.68:</strong> Fileglow has a new light look: clear blue and white, easier to read. A step or a choice that is done is blue everywhere. Settings is easier. Each row has a title and one short line. Pages with switches start with a question. Tap the ? by the question to read the answer. Settings has a page for Home, Folders, Opening files, Photo viewer, Share and Trash. The Look row opens a drawer of pictures to pick from. Help has Self check, a check of what your setup needs, and Share debug bundle, one text file for a bug report. A new page, How Fileglow works, shows with a moving picture how a move keeps your file. App data now connects by itself through wireless debugging on this phone, so Shizuku is not needed. Shizuku and Shevery still work. An FTP copy never writes over a file with the same name. After a copy to a share is cut short, the clean up at the next start never removes whole files or files you added later. The vault asks for the password twice and checks it when it is made. Undo of a rename that only changes big and small letters gives the old name back. When the trash is set to Never, the photo viewer says the photo stays until you empty the trash. The music player and a file job show their own notices.</p>
    <p><strong>New in 1.59:</strong> The Share sheet in the photo viewer keeps clear of the screen sides, like the other sheets. Back closes only the sheet, not the viewer.</p>
    <p><strong>New in 1.58:</strong> A USB stick that Samsung phones name SD Card now shows as USB when a USB storage device is plugged in. Photo viewer sheets keep clear of the screen sides, so a rounded corner no longer hides their frame.</p>
    <p><strong>New in 1.57:</strong> Photos that you move to the trash no longer show up as albums in other gallery apps. In Settings, Home, files and trash, the Trash group has a new row, Undo notice. Choose Undo for 6 seconds, Undo for 3 seconds or No Undo. The Trash page can always put things back, also when you choose No Undo.</p>
    <p><strong>New in 1.56:</strong> Copy and move check the copy before the original goes. Fileglow reads the new copy back and compares its SHA-256 checksum with the original. If the copy is bad, Fileglow removes it and keeps the original. Copies into the vault are checked the same way. While it checks, the job says "Checking the copy". Some SD cards and USB sticks do not keep the modified date of a file. When that happens, the note of the job says so.</p>
    <p><strong>New in 1.55:</strong> Every row in Settings has its icon. The switch rows had none before.</p>
    <p><strong>New in 1.53:</strong> Fileglow shows USB sticks and SD cards as storage, also on phones that Android does not give an app folder on the stick.</p>
    <p><strong>New in 1.52:</strong> The photo viewer has a star key for favourites, a slideshow, Motion Photos and a Photo info page. The video and music player has speed, gestures, subtitles and sound in the background. Tags and folder groups are new, and Hidden from galleries shows the folders that gallery apps skip. In Settings, Home, files and trash, Opening files, each kind of file has a row that says which app opens it.</p>
    <p><strong>New in 1.51:</strong> Every warning and choice opens in a drawer at the bottom of the screen.</p>
    <p><strong>New in 1.50:</strong> The storage buttons moved to the top right of Files. With an SD card or a USB drive in, each folder on the phone shows a button for Internal storage, each SD card and each USB drive. One tap opens it. The copy and move bar at the bottom no longer has them. Home also has the same space on the left and the right.</p>
    <p><strong>New in 1.49:</strong> While you copy or move files, the bar at the bottom has a button for each storage: Internal storage, each SD card and each USB drive. One tap opens it. The buttons show when an SD card or a USB drive is in.</p>
    <p><strong>New in 1.48:</strong> Nothing shows through the buttons at the bottom of the screen any more. Icons and marks stay readable in dark mode on every phone.</p>
    <p><strong>New in 1.47:</strong> Dropbox and OneDrive drives stay apart when two accounts have the same email address. Fileglow knows each drive by the account number that Dropbox or Microsoft gives it, not by the email address.</p>
    <p><strong>New in 1.46:</strong> Settings has one More apps row. It says Other apps by Zanoshky and opens the list of our apps on its own page.</p>
    <p><strong>New in 1.44:</strong> Insider Lifetime is new. It is a one time purchase at 19.99, beside the monthly Insider plan. It is not a subscription. It unlocks Insider and Pro for good. It sits in Settings, under Support the developer.</p>
    <p><strong>New in 1.43:</strong> The folder menu is shorter. Its tools (duplicates, similar photos, sorting photos and mirrors) now live on the Tools tab. Choices in Settings open in a drawer, so pages are shorter. Results show on the page, with no pop up messages. More apps lists all our apps. A purchase unlocks the page you are on at once. About shows when your plan began.</p>
    <p><strong>New in 1.40:</strong> A chosen option shows a blue border, not a tick. This applies to settings and to every menu. The files access screen is clear on Android 10 and 11.</p>
    <p><strong>New in 1.38:</strong> Pro and Insider show the reason when Google Play has no product in your country. Fileglow says that purchases are not possible where Google Play does not work. We fixed a rare crash when the app starts on some Android 16 phones. The Language page makes a name smaller to fit. It does not break a name inside a word.</p>
    <p><strong>New in 1.34:</strong> Every screen uses even spacing. Cards, labels and keys have the same spacing on every screen.</p>
    <p><strong>New in 1.33:</strong> A Tools tab is in the bar. The tab has these tools: duplicates, similar photos, photo sorting, mirrors, and two tiles and workspaces on one page. Each tool has its count. Without Pro, only the plain count shows. Hints above the files show what a folder can tidy. There is a switch for these hints in Settings, Files.</p>
    <p>The Sort and view sheet is fuller. It has Date taken, Added and Length. It has the Gallery view. It groups by day, month, kind or first letter. Workspace tabs are available. Between two tiles, you get Copy, Move, Swap or Close. On tablets, the Tools cards show in two or three columns.</p>
    <p><strong>New in 1.31:</strong> Text sizes are simpler. They are easier to read.</p>
    <p><strong>New in 1.30:</strong> Page titles are smaller. More of each page fits on the screen.</p>
    <p><strong>New in 1.29:</strong> The Settings screen is tidier. About has its own page. Privacy, Help and About are at the end.</p>
    <p><strong>New in 1.28:</strong> Settings, Language: Pick the language of the app. Or follow the phone. Fileglow speaks 23 languages. The same choice is in the phone Settings, under Apps, Fileglow, Language.</p>
    <p><strong>New in 1.25:</strong> A slim Home card shows what you can remove. Below it, every kind shows with its size. Then come Trash, Vault and Wi-Fi transfer. Then come your shares and drives. A running copy has Stop in the header.</p>
    <p>Choose what Home shows in Settings.</p>
    <p>Also new: Song covers come from the album folder. ePub covers are added too. Find on my network works for shares. Checksums are in Details. Look settings show previews.</p>
    <p>Terminal themes shade each kind of file. The vault stays open while you use it. Updates do not block the screen.</p>
    <p><strong>New in 1.7:</strong> Photos open in Fileglow. Pinch the photo to zoom. Swipe to move through the folder. One tap sends a photo to Pure Peek. The Details view has Name, Size, Modified and Kind. Tap a heading to sort. Grids come in three sizes. A pinch changes the size.</p>
    <p>Copy, move and zip keep running after you leave the app. The Wi-Fi transfer PIN is not in notifications. The app has its own fonts for Greek, Cyrillic, Vietnamese and more letters. Big folders open over Shizuku. Insider is an optional plan. Insider users get new features first.</p>
    <p><strong>Since 1.4.23:</strong> OneDrive (Pro) and RAR5 archives are added. The folder menu has Sort, grid or list, and hidden files at the top. Layouts are bigger on tablets and 4K. Copies out of archives and big folders are much faster. Zip bomb protection is added.</p>
    <ul class="shots">
      <li>{shot("home.jpg", HOME_ALT, "Home", "Storage, kinds, recent and jumps.", lazy=False)}</li>
      <li>{shot("files.jpg", FILES_ALT, "Files", "Each folder shows a list or a grid.")}</li>
      <li>{shot("menu.jpg", MENU_ALT, "More", "The menu lists every folder action.")}</li>
      <li>{shot("settings.jpg", SETTINGS_ALT, "Settings", "This is the last item in the bar.")}</li>
    </ul>
""")

page("guide.html", "Guide", "How to use Fileglow. Home, Files, Find and Settings. The file safety promise. The Pro tools.", f"""
    <p class="lbl">Guide</p>
    <h1>How Fileglow works</h1>

    <div class="with-shot">
      <div class="doc">
        <h2>The first start</h2>
        <p>Fileglow asks for All files access. With this access, Fileglow can show, copy, move and delete your files. Fileglow uses this access for nothing else. On Android 10 and older, the storage permission gives the same access.</p>

        <h2>Five places in the bar</h2>
        <p>The bar at the foot of the screen has five places: Home, Files, Tools, Find and Settings. Tap a place to go there. Tap the place you are on to scroll to its top. Settings is the last item. The small pages of Settings open full screen. Tap the Back arrow to go back.</p>

        <h2>Home</h2>
        <p>Home starts with one slim card. The card shows how much storage you can clear, or what fills the phone. The card opens the trash for review.</p>
        <p>Below the card, Home shows your storage. It shows every kind of file with its size: Photos, Videos, Audio, Docs, Download and Apps. Next, Home shows Trash, Vault and Wi-Fi transfer. After that, it shows your shares and drives. Recent shows the files you changed last. Jumps shows the folders you open most.</p>
        <p>While a job runs, the header shows a Stop key. A job copies, moves, zips or unzips files. Choose what Home shows in Settings, Home. Pinned folders get their own cards. Your network shares get cards too. With Pro, your workspaces get cards. A card ends with See all. See all under Recent opens the full Recent list. Home also shows the trash as a row.</p>
      </div>
      {shot("home.jpg", HOME_ALT, "Home", "Home shows storage, kinds, Recent and Jumps.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>Files</h2>
        <p>Files opens your storage as folders. Each folder is a list, a Details view or a grid. Fileglow sorts it by name, date, size or type. Fileglow remembers the choice for each folder. The More menu of a folder has Sort and view. Its tools are on the Tools tab. Set the defaults in Settings. Show hidden files is in Settings, Folders.</p>
        <p>Sort and view has eight sorts. Examples are Date taken, Added and Length. It has these views: List, Compact, Details, Grid and Gallery. It groups files by Day, Month, Kind or First letter. It also has Same shot, which stacks photos that were taken together, and a Favourites choice: All files or Favourites only. Hint chips show above the files. They show what the folder can tidy. The chips are Similar, Duplicates, Sort photos and Mirror. To turn them off, open Settings, Folders, and turn off Hints above the files.</p>
        <p>Details shows these columns: Name, Size, Modified and Kind. It shows as many columns as the screen fits. Tap a heading to sort by it. The grid has small, medium or large sizes. Pinch the grid to change the size one step. On a tablet or a phone turned sideways, the screen shows two columns. The left column shows the folder. The right column shows a preview.</p>
        <p>Tap a file to open it. Fileglow shows previews of photos, videos, PDFs, music, text and code. It also shows what is inside a zip. A song shows the cover from its album folder. An ePub book shows its cover. Details also shows checksums. Calculate the checksums, or paste the checksum that you received. Fileglow then says if the file matches.</p>
        <p>A photo on the phone opens in the Fileglow viewer. Pinch or double tap to zoom. Swipe left and right to move through the photos in the folder. At the top, tap Open in Pure Peek to send the photo to Pure Peek, the full viewer. If Pure Peek is not installed, Get Pure Peek shows. To choose another app for photos, open Settings, Opening files, Photos open in.</p>
        <p>The keys at the foot of the viewer are Move to the trash, Share, a star (Add to favourites), Photo info, Rotate view, Set as and Slideshow. Slideshow opens a sheet: Start slideshow, Time for each photo, Start again at the end and Keep the screen on. A Motion Photo has a Motion key that plays its clip, with Sound on and Sound off. Photo info lists the file, camera, picture and place details. The Photo viewer page in Settings has five switches: Keep the zoom, Pull down to close, Volume keys, Sharp pixels and Touch to pause.</p>
        <p>Fileglow has its own player for videos and music. To use it, open Settings, Opening files. Pick Fileglow's player under Videos open in or Music opens in. Until you do, a video or a song opens in the default app of the phone. The player has Back 10 seconds, Forward 10 seconds, Speed, Loop, Subtitles and a Sleep timer. Hold the screen for 2x speed, double tap to skip 10 seconds, and swipe for brightness and volume. Keep the sound playing lets the sound go on when the screen leaves, with a notice to pause or stop it. Three switches on the Opening files page turn these on or off: Subtitles on for films, Player gestures and Background sound.</p>
        <p>To pick files, touch and hold a row. Or tap the tick in the header. Tap more rows to add them.</p>
        <dl class="rows plate">
          <div><dt>On a file or picked files</dt><dd>Open with, Send to another app, Copy, Move, Rename, Zip, Unzip here, Move to the trash, Delete for good, Details, Copy the path and Pin to Home.</dd></div>
          <div><dt>Copy and move</dt><dd>Pick Copy or Move. Open the folder you want. Then tap Paste here (or Move here). With an SD card or a USB drive in, the top right of Files has a button for each storage, so one tap takes you there, also while you paste.</dd></div>
          <div><dt>Rename many</dt><dd>Pick several files. Tap Rename. Type one name on each line. Or use find and replace.</dd></div>
          <div><dt>Favourites and hidden folders</dt><dd>Pick files, then More, then Add to favourites. A favourite shows a star. Favourites is free. Home has a Collections card with Favourites and Tags. In the More menu of a folder, Hide from gallery apps adds a .nomedia file, so gallery apps stop showing the folder. Show in gallery apps removes it. Hidden from galleries on Home lists the folders that gallery apps skip.</dd></div>
          <div><dt>Dates and names</dt><dd>Pick photos, then More, then Set date taken. Type the date like 2024-01-31 10:15. Fileglow writes the date into a copy and moves the old photo to the trash, so Undo works. In Rename many, Fill from details writes the lines for you: Date taken, Date and counter, Camera model or Original name. When a name is already in use, the Keep both, Skip or Replace question shows the new file as New and the old file as Already here. A copy or move of a folder with more than 1,000 files or 1 GB asks first.</dd></div>
          <div><dt>In a folder's More</dt><dd>New folder, New text file, Select all, Sort and view, Refresh, and the Pro tools for that folder.</dd></div>
        </dl>
      </div>
      {shot("menu.jpg", MENU_ALT, "More", "The More menu lists what a folder can do.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>It never writes over a file</h2>
        <p>Your files can be the only copy of your photos. Safety of your files comes first. All of this is free.</p>
        <dl class="rows plate">
          <div><dt>Names already here</dt><dd>If a paste has names that already exist here, Fileglow asks once. The choices are: Keep both (the new ones get a number), Skip them, or Replace. Replace moves the old file to the trash. It merges folders. Fileglow offers Replace only on the storage of the phone itself.</dd></div>
          <div><dt>Trash and Undo</dt><dd>Move to the trash puts items in a trash on that volume. The trash keeps them for 1, 7, 30 or 90 days, or never empties itself (30 days unless you change it). The choices are 1 day, 7 days, 30 days, 90 days and Never. After a job, a note shows Undo. One tap on Undo brings everything back. The Undo notice row in Settings, Trash, sets how long the note shows: Undo for 6 seconds (the start), Undo for 3 seconds or No Undo. The Trash page can always put things back. Photos in the trash do not show as albums in other gallery apps.<br>The trash page shows a picture of each item. Tap an item to look at it. It stays in the trash. Put everything back sends all items home at once. Choose what to put back lets you pick items. Hold an item to start.</dd></div>
          <div><dt>History</dt><dd>History is on the Tools tab and in the More menu of a folder. It lists each move, copy, rename, zip, sort and delete, newest first, by day. The card on top says how many of them can be undone. Tap a line to see its files, where they came from and where they went. Undo puts them back, also days later and after a restart, and it never writes over a file. If a file was moved again or renamed since, Undo finds it. Search finds a change by the name of a file or a folder. History keeps the last 300 changes for at most 90 days, only on this phone. Files in the vault are left out. A file deleted for good shows as gone and cannot come back. Copies on a share can be undone only right after the job. Keep history is a switch, and Clear history empties the list. History is free.</dd></div>
          <div><dt>History of one file</dt><dd>Pick a file, then More, then Details. The History part lists what happened to this file, newest first, also under an older name or in another folder. Tap a line to open that change with its Undo. A folder has no such list. Look in History for it.</dd></div>
          <div><dt>What else History lists</dt><dd>Files received over Wi-Fi transfer are one line for each batch, and Undo moves them to the trash. A folder that you hide from gallery apps, or show again, is one line. Undo changes only this and never moves the folder. A run of a folder mirror that sent files is one line without Undo, because a mirror only adds copies. A line for the trash says how many days are left. When the days run out, a line says emptied.</dd></div>
          <div><dt>Delete for good</dt><dd>Fileglow always asks first. You cannot undo it.</dd></div>
          <div><dt>Checked copies</dt><dd>Copy and move read the new copy back and compare its SHA-256 checksum with the original before an original goes. This covers every move and copies into the vault. A bad copy is removed and the original stays. While it checks, the job says "Checking the copy". If a card or a stick will not keep the modified dates of files, the note of the job names it. Only one file job runs at a time.</dd></div>
          <div><dt>Leave the app</dt><dd>Copy, move, zip and unzip jobs continue after you leave Fileglow. They also continue when the screen goes off. A notice shows the job, its progress and Stop.</dd></div>
          <div><dt>A copy was cut short</dt><dd>If Fileglow closes during a copy, zip or unzip, the partial copy goes to the trash at the next start. A note explains this. Fileglow never touches the originals.</dd></div>
        </dl>
      </div>
      {shot("delete.jpg", DELETE_ALT, "Delete for good", "Delete for good always asks first.")}
    </div>

    <div class="doc">
      <h2>Find</h2>
      <p>Tap Find in the bar to open the jump box. Type a few letters of a folder or file name. Folders come first. When you tap a file that Fileglow finds, its folder opens. The file is under the cursor. Type a folder path and Fileglow goes straight there. With Pro, Find also matches words inside text, code and Office files.</p>

      <h2>For other apps</h2>
      <p>When another app asks you to pick a file, Fileglow can be the picker. Tap a file to return it. Or tap Select to pick several files. In the share sheet, Fileglow appears as Save a copy. Open a folder. Fileglow saves the shared files there. You get one Undo for all of them.</p>
    </div>
    <div class="doc">
      <h2>Pro</h2>
      <p>Fileglow is free with no ads. Pro is one optional payment through Google Play. It is yours for good: no subscription and no account. These stay free: browsing, previews, copy and move with Undo, the trash, zip and unzip, renaming many files at once, Find and Save a copy. Every safety check stays free too. A Pro control has Pro under its name and opens the list below.</p>
      <dl class="rows plate">
        <div><dt>Network shares</dt><dd>Open your NAS, PC or server as folders. The protocols are SMB, SFTP, FTP and WebDAV. To add one, open Settings, Pro, Shares and cloud. Press Try it before you press Save. Find on my network looks for NAS boxes and PCs on your Wi-Fi. You do not type an address. Tap one to fill in the form. Then add your user name and password.</dd></div>
        <div><dt>Dropbox and OneDrive</dt><dd>Open your Dropbox or OneDrive as folders. You sign in on their own page. Microsoft has not finished its check of Fileglow yet. Until then, the sign in page of OneDrive says Unverified.</dd></div>
        <div><dt>Films from your shares</dt><dd>Play here plays films straight from the share. Subtitles show beside the film. Or press Play in another app. Or press Fetch it whole, then open it.</dd></div>
        <div><dt>Wi-Fi transfer</dt><dd>Move files to and from the browser of a computer. Wi-Fi transfer is off until you start it. On the computer, open the address that shows. Then type the PIN. The PIN shows only on the transfer page in Fileglow. It never shows in the notification. Only one computer connects at a time. Wi-Fi transfer stops on its own after 15 idle minutes. It also stops after five wrong PINs, or when you leave Wi-Fi.</dd></div>
        <div><dt>Vault</dt><dd>The vault holds files. It seals them with a password of 15 or more characters. You make it in three steps: choose the password, type it again, then make the vault. The vault checks that both are the same, and that the password is long enough, when it is made. Other apps cannot see the files. The vault locks two minutes after you leave Fileglow. A vault that you made opens with its password. It opens with or without Pro.</dd></div>
        <div><dt>Archives as folders</dt><dd>Open a zip, 7z, rar (RAR5 too) or tar file as a folder. The folder is read only. To change a file, copy it out. A move out of an archive makes a copy. Fileglow stops a file that unpacks to more than the free space. This happens before the phone fills.</dd></div>
        <div><dt>Search inside files</dt><dd>Find files by the words in them. The index is private and stays on the phone.</dd></div>
        <div><dt>Two tiles</dt><dd>Show two folders at once. On a wide screen, they sit side by side. On a phone, they stack. Between the tiles, you get Copy, Move, Swap and Close. Save the two folders as a workspace on Home. Switch between workspaces with the tabs. On a share tile, Mirror here starts a folder mirror.</dd></div>
        <div><dt>Tools tab</dt><dd>The Tools tab holds one page for duplicates, similar photos, sorting photos, mirrors, two tiles and workspaces, and History. Each tool card shows a real count. Fileglow works out each count in the background. Without Pro, only the plain count shows. On tablets, the cards sit in two or three columns.</dd></div>
        <div><dt>Folder mirrors</dt><dd>A folder mirror keeps a phone folder copied to a folder on your share. It copies over Wi-Fi while the phone charges. Fileglow reads back and checks each file. It never deletes anything.</dd></div>
        <div><dt>Find duplicates</dt><dd>Find duplicates lists files with the very same bytes. Fileglow checks each file whole. Each file shows a picture, on a page of its own. The oldest file stays, unless you keep another. Compare shows a set side by side. The rest of the files go to the trash. Undo puts them back.</dd></div>
        <div><dt>Similar photos</dt><dd>Similar photos finds shots that look alike. These shots are taken seconds apart, such as a burst or a few tries at one picture. They match even when a few pixels differ. Each set suggests its sharpest photo to keep. Fileglow chooses nothing until you tap. Tap Choose all but the sharpest, or tap Keep only this on the one you like. Compare shows sharpness, time and size side by side. Photos go to the trash. Undo puts them back.</dd></div>
        <div><dt>Sort photos</dt><dd>Fileglow puts photos into folders. It sorts by where and when you took each photo. It uses a place list inside the app. A preview shows the folder tree first. Nothing moves until you press Sort. To put photos back, use More in the folder. This undoes the sort, even days later.</dd></div>
        <div><dt>Tags and folder groups</dt><dd>Pick files, then More, then Tag this. Type a new tag or tap a tag in use. Home, Collections, Tags lists every tag and opens the files that carry it. A tag can be renamed or deleted. Deleting a tag takes it off every file. The files stay as they are. Pick folders, then More, then Folder group. A folder group opens its folders together as one grid. Nothing moves on disk. Without Pro, a tag or a group that is already made still opens.</dd></div>
        <div><dt>Share without hidden data</dt><dd>Share without hidden data sends a copy of a photo or video. The copy has no place, camera, dates or owner details. The original stays as it is. Fileglow leaves out a file whose hidden data it cannot take out, and says so. A Motion Photo goes out as the photo, without its short video. To make it the rule for every share, turn on Clean share in Settings, Share.</dd></div>
        <div><dt>App data</dt><dd>Open Android/data and obb. Android keeps them shut to every app, but the shell may open them. Fileglow reaches the shell through wireless debugging on this phone, with no second app. In the More menu of a folder, choose App data. Fileglow shows the steps: Developer options on, Wi-Fi, and the pairing code. When Android shows the code, open the Fileglow notification and tap the six digits on its number keys. Prefer a keyboard? Tap Use the keyboard. After a restart, open App data again. On Android 10 and 11, Fileglow cannot pair by itself, so you run one command on a computer after each restart. If you already use Shizuku or Shevery, either works too. Folders of many thousand files open as well. Nothing leaves the phone.</dd></div>
      </dl>
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>Settings</h2>
        <p>Settings is the last item in the bar. It shows cards of rows. Each row has a title and one short line that says what is set now. A row opens its own small page. A page of switches starts with a question. Tap the ? by the question to read what the switches do. The switches are below it. Choices open in a drawer, so pages are short. The arrow at its top left takes you back. Privacy, Help and About sit at the end, after the paid rows.</p>
        <dl class="rows plate">
          <div><dt>Look</dt><dd>The Look row opens a drawer of pictures. Pick Follow the phone, Light, Dark or Black. Fileglow starts on Follow the phone: Light by day and Dark at night. Black is true black for OLED. Below them are the looks of Phosphor and Hyprtile. The terminal looks shade each kind of file in its own colour.</dd></div>
          <div><dt>Fine tune</dt><dd>The parts of a look: Style, Theme, Picture and CRT tube, with a small preview of Home that changes as you pick. Match my launcher is here too. If Phosphor or Hyprtile is your home screen, turn it on to take its look.</dd></div>
          <div><dt>Language</dt><dd>Pick the language that Fileglow speaks. Or pick Follow the phone. The page shows the language that Fileglow speaks now. Words, dates and numbers follow your pick. The phone itself does not change.</dd></div>
          <div><dt>Home</dt><dd>Switches for what Home shows: Verdict, Tools, Recent, Jumps, Network shares and Collections.</dd></div>
          <div><dt>Folders</dt><dd>The defaults for every folder: Show folders as, Thumbnails, Sort folders by, Group by and Text size of the lists. When some folders were set by hand, Use these in every folder puts them back. Switches: Folders first, Show hidden files, Light up places, Hints above the files, Number picks, Preview column and Size on grid cells.</dd></div>
          <div><dt>Opening files</dt><dd>One row for each kind of file: Photos open in, Videos open in, Music opens in, PDFs open in, Documents open in, Text and code open in, Archives open in and Other files open in. Each row lists Fileglow's own viewer or player where there is one, Ask every time, The phone's default and every app on the phone that can open the kind. Photos and archives start on Fileglow. The other kinds start on the phone's default. Switches for the player: Subtitles on for films, Player gestures and Background sound.</dd></div>
          <div><dt>Photo viewer</dt><dd>Five switches: Keep the zoom, Pull down to close, Volume keys, Sharp pixels and Touch to pause.</dd></div>
          <div><dt>Share</dt><dd>Clean share (Pro). Every share is a copy with no place, camera, dates or owner details. The original stays as it is.</dd></div>
          <div><dt>Trash</dt><dd>Ask first before a move to the trash, Undo notice (Undo for 6 seconds, Undo for 3 seconds or No Undo), Keep things in the trash for (1, 7, 30 or 90 days, or Never) and Open the trash.</dd></div>
          <div><dt>Pro</dt><dd>The Pro tools and the buy key, then Shares and cloud, Wi-Fi transfer, Folder mirrors and Vault.</dd></div>
          <div><dt>Support the developer</dt><dd>If Fileglow helps you, you can support it. Insider is an optional subscription. It costs 0.99 a month through Google Play. The money pays for bug fixes. It also pays for the Dropbox and OneDrive links to keep working. Insiders get new features first. We read their requests first. They get an Insider mark in About. Insider Lifetime is a one time purchase at 19.99 instead. It is not a subscription. It unlocks Insider and Pro for good.<br>When you subscribe, the row says Unlocked. Thank you. It opens Google Play. There you can cancel at any time.</dd></div>
          <div><dt>More apps</dt><dd>One row, Other apps by Zanoshky. It opens the list of all our apps on its own page.</dd></div>
          <div><dt>Privacy</dt><dd>The page shows the promises as red ban chips. It lists every permission that Fileglow holds, and why. It explains how Fileglow keeps shares and transfers safe. It also shows the privacy policy in full.</dd></div>
          <div><dt>Help</dt><dd>A card of three rows. How Fileglow works is a page with a moving picture that shows why a move is safe. Help has the User guide, Report a bug or idea, Privacy policy and Share debug bundle. Self check checks what your setup needs.</dd></div>
          <div><dt>Self check</dt><dd>Self check looks at what Fileglow needs: All files access, Notifications, App data (with Pro) and Folder mirrors (when you have one). It says Fine, Look at this or Note for each. A row that needs work opens the page where you put it right. Check again reads the phone again. Copy result copies the lines, to paste into a bug report. Nothing leaves your phone.</dd></div>
          <div><dt>Share debug bundle</dt><dd>On the Help page. It makes one text file: the app version, your phone, the permissions given, the settings as on, off or a number, and the last events. It holds no file name, folder name, address or account. You send it yourself from the share sheet, for example with a bug report.</dd></div>
          <div><dt>About</dt><dd>About is the last row. It has a page of its own. The page shows the version and when your plan began. Your files go only where you send them. Fileglow has no server of its own.</dd></div>
        </dl>
      </div>
      {shot("settings.jpg", SETTINGS_ALT, "Settings", "Cards of rows. Each row says what is set.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>Your launcher's look</h2>
        <p>Fileglow starts on Follow the phone. It uses Light by day and Dark at night. It keeps the look you pick. To wear the look of your launcher, turn on Match my launcher in Settings, Fine tune. With Hyprtile as your home screen, you get tiles with gradient borders. With Phosphor, you get a glowing terminal on true black. Or pick Light, Dark, Black or any of 84 themes.</p>
      </div>
      {shot("terminal.jpg", TERMINAL_ALT, "A terminal look", "From Phosphor, the launcher.")}
    </div>


    <div class="with-shot">
      <div class="doc">
        <h2>Privacy</h2>
        <p>Fileglow has no ads, no account, no tracking, no analytics, no crash reports and no AI. Fileglow goes online only for what you set up. These are your own shares and Dropbox, Wi-Fi transfer to your computer, and the Google Play purchase. Sort photos finds places with a list inside the app. Nothing about your photos goes online. Fileglow encrypts share passwords. It keeps the key in the Android keystore. Fileglow refuses an SFTP server whose key changed. Fileglow never asks for location, contacts, camera or microphone.</p>

        <h2>Accessibility</h2>
        <p>Every row has a TalkBack label. Touch targets are at least 48 dp. Everything fits at 200% text size. The text size of the lists has its own setting. Find it in Settings, Folders.</p>
      </div>
      {shot("privacy.jpg", PRIVACY_ALT, "Privacy", "Every promise and permission.")}
    </div>
""")

page("cookbook.html", "Cookbook", "Short Fileglow recipes. Undo a delete. Copy without overwriting. Connect a NAS or OneDrive. Send files over Wi-Fi. Find duplicates. Sort photos. Use the vault. And more.", f"""
    <div class="doc">
    <p class="lbl">Cookbook</p>
    <h1>Short recipes</h1>
    <p>Each recipe takes a few taps. A recipe marked Pro needs Pro. The other recipes are free.</p>

    <h2>Undo a change from yesterday</h2>
    <ol><li>Open the Tools tab, then tap Open on the History card.</li><li>Find the line, for example 3 photos, moved. Or tap the magnifier and type a file name.</li><li>Tap the line, then tap Undo. The files go back where they were.</li></ol>

    <h2>See what happened to a file</h2>
    <ol><li>Hold the file, then tap More, then Details.</li><li>Look at the History part. It says when the file was moved, renamed or put back.</li><li>Tap a line, then tap Undo to take that change back.</li></ol>

    <h2>Restore a deleted file</h2>
    <ol><li>Tap Undo in the note after the job. You can set how long the note shows, or turn it off, in Settings, Trash, Undo notice.</li><li>If you missed the note, open the trash from Home. Tap an item to look at it.</li><li>Tap Put everything back. Or tap Choose what to put back, then tap the items you want.</li></ol>

    <h2>Copy without overwriting</h2>
    <ol><li>Pick the files, then tap Copy.</li><li>Open the folder that you want. Tap Paste here.</li><li>If a name is in use, pick Keep both. The new files get a number.</li></ol>

    <h2>Rename a batch of photos</h2>
    <ol><li>Touch and hold one photo. Then tap the others.</li><li>Tap Rename. Then use find and replace. For example, replace IMG_ with Rome_.</li></ol>

    <h2>Open your NAS or PC (Pro)</h2>
    <ol><li>Open Settings, Pro, Shares and cloud.</li><li>Pick SMB, SFTP, FTP or WebDAV. Fill in the address, user and password.</li><li>Press Try it, then Save. The share shows on Home.</li></ol>

    <h2>Connect Dropbox or OneDrive (Pro)</h2>
    <ol><li>Open Settings, Pro, Shares and cloud.</li><li>Pick Dropbox or OneDrive. Sign in on its own page.</li></ol>

    <h2>Send files to a computer (Pro)</h2>
    <ol><li>Open Settings, Pro, Wi-Fi transfer. Start it.</li><li>On the computer, open the browser. Go to the address that Fileglow shows. Type the PIN.</li><li>Fileglow stops after 15 idle minutes. It also stops when you leave Wi-Fi.</li></ol>

    <h2>Remove duplicates (Pro)</h2>
    <ol><li>Open the folder, then open the Tools tab and choose Find duplicates.</li><li>Check the list. The oldest copy stays. The rest go to the trash. Undo puts them back.</li></ol>

    <h2>Keep the sharpest shot in a burst (Pro)</h2>
    <ol><li>Open a folder, for example DCIM. Then open the Tools tab and choose Similar photos.</li><li>Each set shows the sharpest photo first. Tap Compare to see them side by side.</li><li>Tap Choose all but the sharpest. Or tap Keep only this on the photo you like. Then tap Trash, and tap again. Undo puts them back.</li></ol>

    <h2>Sort photos by place and date (Pro)</h2>
    <ol><li>Open DCIM or Pictures, then open the Tools tab and choose Sort photos.</li><li>Look at the preview tree, then press Sort.</li><li>If you change your mind, tap More, Put photos back.</li></ol>

    <h2>Keep files in the vault (Pro)</h2>
    <ol><li>Make a vault. Use a password of 15 or more characters. A few words make a good password.</li><li>Move files in. The vault locks two minutes after you leave Fileglow.</li></ol>

    <h2>Mirror a folder to your NAS (Pro)</h2>
    <ol><li>Open the folder, then open the Tools tab and choose Mirror.</li><li>Pick the share folder. The mirror runs on Wi-Fi when the phone charges. It never deletes.</li></ol>

    <h2>Show a USB stick or an SD card</h2>
    <ol><li>Plug in the USB stick or the SD card.</li><li>Open Files. In a folder on the phone, tap its button at the top right.</li><li>The buttons are Internal storage, each SD card and each USB drive. Tap one to open it.</li></ol>

    <h2>Pick a favourite photo</h2>
    <ol><li>Open the photo. Tap the star key at the foot.</li><li>To see all favourites, open Home. Tap Favourites in the Collections card.</li></ol>

    <h2>Play a slideshow</h2>
    <ol><li>Open a photo in a folder with more photos.</li><li>Tap Slideshow at the foot. Pick Time for each photo.</li><li>Tap Start slideshow. To stop it, tap Back.</li></ol>

    <h2>Choose the app that opens a kind of file</h2>
    <ol><li>Open Settings, Opening files.</li><li>Tap a row, for example Videos open in.</li><li>Pick Fileglow's player, Ask every time, The phone's default, or an app from the list.</li></ol>

    <h2>Watch a film at another speed</h2>
    <ol><li>Under Opening files, pick Fileglow's player for Videos open in.</li><li>Tap a film. Tap Speed in the player.</li><li>To go faster for a moment, hold the screen. It plays at 2x while you hold.</li></ol>

    <h2>Tag files (Pro)</h2>
    <ol><li>Pick the files. Tap More, then Tag this.</li><li>Type a new tag and tap Add. Or tap a tag that is in use.</li><li>To find them later, open Home. Tap Tags in the Collections card.</li></ol>

    <h2>Open folders together (Pro)</h2>
    <ol><li>Pick the folders. Tap More, then Folder group.</li><li>Tap New group from these folders. Type a Group name.</li><li>The group shows on Home as a card. It opens its folders as one grid. Nothing moves on disk.</li></ol>

    <h2>Hide a folder from gallery apps</h2>
    <ol><li>Open the folder. Tap More, then Hide from gallery apps.</li><li>To show it again, tap More, then Show in gallery apps. Home also lists these folders under Hidden from galleries.</li></ol>

    <h2>Share a photo without hidden data (Pro)</h2>
    <ol><li>Pick the photos. Tap Share. On the sheet, tap Share without hidden data.</li><li>The copy has no place, camera, dates or owner details. The original stays as it is.</li></ol>

    <h2>Check what your setup needs</h2>
    <ol><li>Open Settings, Self check.</li><li>Read each row. Tap a row that says Look at this to put it right.</li><li>Tap Check again. Tap Copy result to paste the lines into a bug report.</li></ol>

    <h2>Send a debug bundle with a bug report</h2>
    <ol><li>Open Settings, Help. Tap Share debug bundle.</li><li>Pick an app to send the text file. The file holds no file name, folder name, address or account.</li></ol>

    <h2>Change the language</h2>
    <ol><li>Open Settings, Language.</li><li>Pick a language. Or pick Follow the phone to use the language of the phone.</li></ol>

    <h2>Use your launcher look</h2>
    <ol><li>Open Settings, Fine tune.</li><li>If Phosphor or Hyprtile is your home screen, turn on Match my launcher. If not, open Settings, Look and pick a launcher look.</li></ol>

    <h2>Support Fileglow monthly</h2>
    <ol><li>Open Settings, Support the developer.</li><li>Tap Insider. Google Play shows the price and how to cancel.</li></ol>
    <p>This is optional. Insiders get new features first. We read their requests first. To manage or cancel, tap the row again.</p>
    </div>
""")

page("runbook.html", "Runbook", "Fixes for Fileglow when a share, a copy, an unzip, OneDrive, search, Android/data, Pro or the subscription goes wrong.", f"""
    <div class="doc">
    <p class="lbl">Runbook</p>
    <h1>When something goes wrong</h1>
    <p>This page shows what you see, why it happens and how to fix it. More answers are in the <a href="faq.html">questions</a>.</p>

    <h2>A share will not connect</h2>
    <p>Fileglow shows one of three reasons. The server was not found. The server refused the connection. The server did not answer.</p>
    <ol><li>Check the address and the port. Make sure sharing is on.</li><li>Make sure the server is on the same network as the phone.</li><li>Check the user name, the password and the shared folder name.</li><li>Fileglow refuses an SFTP server that has a changed key. This is on purpose. If you reinstalled the server, remove the share. Then add it again.</li></ol>

    <h2>It says a share is not on a home or office network</h2>
    <p>Plain FTP sends the password unencrypted. WebDAV with HTTPS off does too. Fileglow sends the password only to a server at a home or office address. It never sends it across the internet. It never sends it on the Wi-Fi of a cafe. A mirror to such a share runs only on the Wi-Fi of its server.</p>
    <ol><li>Turn on HTTPS for WebDAV, or FTPS, or use SFTP.</li><li>Or use the local address of the server while you are on its network.</li></ol>

    <h2>It says a copy was cut short</h2>
    <p>Fileglow closed during a copy, zip or unzip. Fileglow put the half made copy in the trash. Fileglow did not change the originals.</p>
    <ol><li>Copy or move again.</li></ol>

    <h2>An unzip or a copy out of an archive stopped</h2>
    <p>The file unpacks to more than the free space. Fileglow stops before the phone fills. A zip bomb cannot harm it.</p>
    <ol><li>Free up space, or unzip to a drive with more room.</li><li>Do not open a small zip that says it holds gigabytes. It is not worth it.</li></ol>

    <h2>OneDrive says Unverified</h2>
    <p>Microsoft has not finished its check of Fileglow as a publisher. The sign in still happens on the Microsoft page.</p>
    <ol><li>Make sure the page is the Microsoft sign in page. Then continue.</li></ol>

    <h2>Search inside files misses some</h2>
    <p>The private index stops after the first 100,000 files.</p>
    <ol><li>Search from the folder that you need, not from the whole phone.</li></ol>

    <h2>Android/data is empty</h2>
    <p>Android keeps this folder closed to file managers.</p>
    <ol><li>With Pro, open More in a folder and choose App data. Follow the steps. Turn on Developer options (Settings, About phone, tap Build number 7 times). Join a Wi-Fi network. Open Wireless debugging and tap Pair with code. Open the Fileglow notification and tap the six digits on its number keys. Prefer a keyboard? Tap Use the keyboard.</li><li>If Notifications are off, allow them first. The digits are tapped in a notice.</li><li>If the keyboard does not react in the notification, use the number keys.</li><li>After a restart, open App data again. On Android 10 and 11, run adb tcpip 5555 from a computer once after each restart.</li><li>If you use Shizuku or Shevery, start it and allow Fileglow instead.</li></ol>

    <h2>Self check says Look at this</h2>
    <p>Self check is in Settings, Help. Each row says Fine, Look at this or Note. A row that needs work opens the page where you put it right.</p>
    <ol><li>All files access: allow it in the Android page that opens. Without it Fileglow cannot show your files.</li><li>Notifications: a copy or move still runs, but shows no progress when you leave the app. Allow notices if you want to see it.</li><li>App data: open App data from the More menu of a folder and follow the steps. With Shizuku, start Shizuku and allow Fileglow.</li><li>Folder mirrors: a mirror runs on Wi-Fi while the phone charges. Tap Mirror now to run one.</li><li>Tap Check again. To send the result with a bug report, tap Copy result.</li></ol>

    <h2>A mirror or Wi-Fi transfer stopped</h2>
    <p>Mirrors run on Wi-Fi while the phone charges. They run about every six hours. Wi-Fi transfer stops in three cases. It stops after 15 idle minutes. It stops after five wrong PINs. It stops when the phone leaves Wi-Fi.</p>
    <ol><li>Tap Mirror now. Or start Wi-Fi transfer again to get a fresh PIN.</li></ol>

    <h2>A drive is still listed after removing it</h2>
    <p>Drives that you saved before stay on the phone until you disconnect them.</p>
    <ol><li>Open Settings, Pro, Shares and cloud.</li><li>Tap the drive. Then tap Disconnect.</li></ol>

    <h2>A USB stick or an SD card does not show</h2>
    <p>Fileglow lists the storage that Android mounts. A stick with a file system that Android does not read stays hidden. A phone with no OTG support cannot read a stick either.</p>
    <ol><li>Take the stick out and plug it in again. Wait a few seconds.</li><li>Open Files. In a folder on the phone, look for its button at the top right.</li><li>Check that another app on the phone can see the stick. If no app can, Android has not mounted it.</li></ol>

    <h2>A film opens in another app</h2>
    <p>Videos and music open in the default app of the phone until you choose Fileglow's player.</p>
    <ol><li>Open Settings, Opening files. Tap Videos open in or Music opens in.</li><li>Pick Fileglow's player.</li></ol>

    <h2>The sound stops when the screen goes off</h2>
    <ol><li>Open Settings, Opening files. Turn on Background sound.</li><li>Make sure that Android lets Fileglow show notices. The player goes on with a notice to pause or stop it.</li></ol>

    <h2>Tag this or Folder group says Pro</h2>
    <p>Making a tag or a folder group is part of Pro. A tag or a group that you already made still opens.</p>
    <ol><li>Unlock Pro in Settings, Pro. Then try again.</li></ol>

    <h2>A file is missing from a share without hidden data</h2>
    <p>Fileglow cannot take the hidden data out of every file type. It leaves such a file out and says which one. The short video behind a Motion Photo is left out on purpose.</p>
    <ol><li>Tap Share the rest to send the other files. Or turn off Share without hidden data for that file.</li></ol>

    <h2>Pro is still locked</h2>
    <ol><li>Sign in to the Play Store with the Google account that bought Pro.</li><li>Open Settings, Pro again.</li></ol>

    <h2>The subscription will not start</h2>
    <p>Insider runs through Google Play. Insider cannot start in three cases. The phone has no account in the Play Store. The Play Store is out of date. The Fileglow copy did not come from Google Play.</p>
    <ol><li>Open the Play Store once. Check that it has your account.</li><li>Update Fileglow and the Play Store. Then try the row again.</li></ol>
    <p>To cancel, tap the same row. Or open the Play Store, then your profile, then Payments and subscriptions.</p>
    </div>
""")

page("faq.html", "Questions", "Answers to common questions about Fileglow. Find out what to try when something does not work.", f"""
    <div class="doc">
    <p class="lbl">Questions</p>
    <h1>Questions and fixes</h1>

    <h2>Why does it need All files access?</h2>
    <p>Fileglow needs it to show, copy, move and delete your files. It uses it for nothing else. On Android 10 and older, the storage permission does the same.</p>

    <h2>Does Fileglow go online?</h2>
    <p>Fileglow goes online only for what you set up. That is your own network shares, Dropbox and Wi-Fi transfer to your computer. Google Play handles the Pro purchase. Fileglow has no server of its own. See the <a href="privacy.html">privacy policy</a>.</p>

    <h2>I deleted something by mistake</h2>
    <p>Tap Undo in the note that shows after the job. Settings, Trash, Undo notice sets it to 6 seconds, 3 seconds or No Undo. You can also open the trash from Home. The path is Settings, Trash, Open the trash.</p>
    <p>History, on the Tools tab, lists every change with its own Undo, also days later.</p>
    <p>In the trash, use Put everything back or Choose what to put back. Items stay in the trash for 1, 7, 30 or 90 days, or until you empty it if you pick Never. You set the period in Settings, Trash. Only Delete for good skips the trash. Fileglow always asks first. Network shares have no trash. Be careful with them.</p>

    <h2>It says a copy was cut short</h2>
    <p>Fileglow closed while it copied, zipped or unzipped. It put the half made copy in the trash. It did not change the originals. You can copy or move again.</p>

    <h2>My network share will not connect</h2>
    <p>Fileglow gives the reason in plain words. If it could not find the server, check the address. If the server refused the connection, check the address, the port, and that sharing is on. If the server did not answer, check that it is on. Check that it is on the same network as the phone.</p>
    <p>Also check the user name, the password and the name of the shared folder. Fileglow refuses an SFTP server whose key has changed. This is intended. If you reinstalled the server, remove the share. Then add it again.</p>

    <h2>Where are Google Drive and OneDrive?</h2>
    <p>Dropbox and OneDrive both work, with Pro. Google Drive is not in Fileglow yet.</p>

    <h2>I forgot my vault password</h2>
    <p>Nobody can open the vault without the password. This includes us. This keeps the vault safe. Pick a password that you can remember. A few words make a good password.</p>

    <h2>I bought Pro but it is still locked</h2>
    <p>Fileglow checks the purchase with Google Play. Sign in to the Play Store with the Google account that bought Pro. Then open Settings, Pro again.</p>

    <h2>What is Insider?</h2>
    <p>Insider is an optional subscription. It costs 0.99 USD or EUR a month. It is for users who want to help more. It pays for bug fixes. It also pays for the Dropbox and OneDrive links to keep working. Insiders get new features before everyone else. Each feature opens to every user on a set date.</p>
    <p>We read their bug reports and ideas first. Insiders get an Insider mark in About. The mark shows their date. Nothing free or in Pro will ever move behind Insider. Find Insider in Settings, under Support the developer. Cancel at any time in Google Play. Insider Lifetime has nothing to cancel.</p>

    <h2>Sort photos made no place folders</h2>
    <p>Only photos with a place get a place folder. Fileglow can ask for Photo locations. It asks only when no photo shows its place. Sort photos works on the internal storage of the phone. Copy photos there first. To undo a sort, use Put photos back in the More menu of the folder.</p>

    <h2>A folder mirror did not run</h2>
    <p>Mirrors run on Wi-Fi while the phone charges. They run about every six hours. The Mirror now button runs one on Wi-Fi. If Android stops a run, the next run continues. Fileglow never deletes anything on either side.</p>

    <h2>Wi-Fi transfer stopped</h2>
    <p>Wi-Fi transfer stops on its own. This happens after 15 idle minutes, after five wrong PINs, or when the phone leaves Wi-Fi. It lets in one computer at a time. Start it again to get a fresh PIN.</p>

    <h2>I cannot install an app file</h2>
    <p>Fileglow does not install apps itself. The Install with Android's installer option opens the folder in the Files app of the phone. Tap the file there.</p>

    <h2>Android/data is empty</h2>
    <p>Android keeps it closed. With Pro, the App data option in the More menu of a folder opens it. Fileglow connects through wireless debugging on this phone, with no second app. The steps show on screen. Shizuku and Shevery work too. See the <a href="runbook.html">runbook</a> if it will not connect.</p>

    <h2>Where are my favourites and tags?</h2>
    <p>Open Home. The Collections card has Favourites and Tags. Folder groups have a card below it. You can hide these cards. Open Settings, Home. Turn off Collections. Fileglow keeps them on the phone, in its own list. The files stay in their folders.</p>

    <h2>Does Hidden from galleries delete anything?</h2>
    <p>No. Hide from gallery apps adds a file named .nomedia to the folder. Gallery apps skip a folder that has it. Show in gallery apps removes that file. Your photos stay where they are.</p>

    <h2>Which app opens my files?</h2>
    <p>Photos and archives open in Fileglow. Other kinds open in the default app of the phone. You can change each kind. Open Settings, Opening files. Open with in the menu of a file always asks.</p>

    <h2>No launcher look</h2>
    <p>Match my launcher needs Phosphor or Hyprtile as your home screen. If you have neither, pick a ready look in Settings, Look.</p>

    </div>
""")

page("report.html", "Report a bug", "Report a Fileglow bug. Ask for a feature on GitHub.", f"""
    <div class="doc" style="max-width:none">
    <p class="lbl">Report</p>
    <h1>Report a bug or ask for a feature</h1>
    <p style="margin-top:16px">Did you find a problem, or do you have an idea? Tell us on GitHub. You need only a free GitHub account.</p>
    <div class="cards">
      <div class="card plate"><h2 class="h3">Bug report</h2><p>Use it when something does not work, looks wrong or crashes.</p><a class="key filled" href="{REPO}/issues/new?template=bug_report.yml">Report a bug</a></div>
      <div class="card plate"><h2 class="h3">Feature request</h2><p>Use it to ask for a tool. You can also ask for anything that you want Fileglow to do.</p><a class="key tonal" href="{REPO}/issues/new?template=feature_request.yml">Ask for a feature</a></div>
    </div>
    <p id="insider" hidden><b>Insider:</b> We read your request first. The title starts with [insider]. This makes it stand out.</p>
    <script>
    document.addEventListener('DOMContentLoaded',function(){{if(!/[?&]insider=1(&|$)/.test(location.search))return;
    var n=document.getElementById('insider');if(n)n.hidden=false;
    document.querySelectorAll('a[href*="/issues/new"]').forEach(function(a){{var t=/feature_request/.test(a.href)?'[insider] [idea] ':'[insider] [bug] ';a.href+='&title='+encodeURIComponent(t)}});
    document.querySelectorAll('a[href^="mailto:"]').forEach(function(a){{a.href+=(a.href.indexOf('?')<0?'?':'&')+'subject='+encodeURIComponent('Insider: ')}})}});
    </script>
    </div>
    <div class="doc">
    <h2>Before you write</h2>
    <ul>
      <li>Search the <a href="{REPO}/issues">open issues</a> first. If your issue is there, add a thumbs up or a comment.</li>
      <li>Check the <a href="faq.html">questions and fixes</a> page.</li>
      <li>Put one problem in each report. This makes it faster to fix.</li>
    </ul>

    <h2>What helps</h2>
    <dl class="rows plate">
      <div><dt>App version</dt><dd>Settings, About, or Android settings, Apps, Fileglow.</dd></div>
      <div><dt>Device and Android version</dt><dd>Android settings, About phone.</dd></div>
      <div><dt>The debug bundle</dt><dd>Settings, Help, Share debug bundle. Attach the text file. It holds no file name, folder name, address or account.</dd></div>
      <div><dt>Which screen or feature</dt><dd>Home, Files, Find, a file action, the trash, a share, a Pro tool, or Settings.</dd></div>
      <div><dt>Steps</dt><dd>List what you did, one step on each line. This lets us repeat the steps.</dd></div>
      <div><dt>Expected and actual</dt><dd>Write what you expected. Then write what happened instead.</dd></div>
      <div><dt>A picture or a recording</dt><dd>Add a screenshot or a short screen recording. Drag it into the form.</dd></div>
    </dl>
    <p style="margin-top:16px">Issues on GitHub are public. Before you attach a screenshot, crop or cover private content. Private content includes file names, share addresses and photos.</p>

    <h2>Other ways</h2>
    <p>If you do not use GitHub, write to <span class="mail">{MAIL}</span>. Or <a href="mailto:{MAIL}">write an email</a>.</p>
    </div>
""")


# Pages ported from the old site (privacy, terms, whitepaper, what's new): src/<name>.body.html holds
# title, description, h1, lede, a line "@@@", then the body. Links are already the guide's own.
for _n, _label in (("privacy", "Legal"), ("terms", "Legal"), ("whitepaper", "Whitepaper"), ("changelog", "What's new")):
    _t, _d, _h, _l, _b = (D.parent / "src" / f"{_n}.body.html").read_text().split("\n", 4)
    _b = _b.split("@@@\n", 1)[1].strip()
    page(f"{_n}.html", _t.split(" for Fileglow")[0] if _n in ("privacy", "terms") else _h, _d,
         f"""    <p class="lbl">{_label}</p>
    <h1>{_h}</h1>
    <p class="lede">{_l}</p>
    <div class="doc">
{_b}
    </div>
""")

sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f'  <url><loc>{SITE if n == "index.html" else SITE + n}</loc></url>\n' for n in PAGES_OUT) + '</urlset>\n'
(D / "sitemap.xml").write_text(sm)
