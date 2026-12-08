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
    nav = "".join(f'<a class="hide-s" href="{h}"{" aria-current=\"page\"" if h == name else ""}>{t}</a>' for h, t in NAV)
    foot = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == name else ""}>{t}</a>' for h, t in
                   [("index.html", "Home"), ("guide.html", "Guide"), ("faq.html", "Questions"), ("changelog.html", "What's new"),
                    ("whitepaper.html", "Whitepaper"), ("report.html", "Report a bug"), ("privacy.html", "Privacy"), ("terms.html", "Terms")])
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title} · Fileglow user guide</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#f6f7f9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<meta property="og:title" content="{title} · Fileglow user guide">
<meta property="og:description" content="{desc}">
<link rel="icon" href="img/icon.svg" type="image/svg+xml">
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
MENU_ALT = "The More sheet of a folder: App data with Shizuku, New folder, New text file, Select all, Sort photos into folders, Find duplicates, Mirror to a share, Pin to Home and Refresh."
SETTINGS_ALT = "Settings: a Files card with Look, Home, files and trash, and Pro, an App card with Privacy and Help and feedback, then More apps, each row saying what is set now."
LOOK_ALT = "The Look page: Follow the phone, Light, Dark and Black tiles with Dark chosen, the Match my launcher switch, and launcher looks such as Blue light and Hyper drawn as little file lists."
PRIVACY_ALT = "Privacy: red ban chips No ads, No tracking, No analytics, No crash reports, No error reports, No account and No AI, then All files access, Internet, Photo locations and Network state with the reason for each."
DELETE_ALT = "A sheet over the folder list in Light: Delete for good? DCIM will be gone, not in the trash. This cannot be undone. With Cancel and Delete."
TERMINAL_ALT = "Fileglow Home in a blue Phosphor terminal look: internal storage 1.87 GB free, the kind tiles, Recent and Jumps in glowing mono type, with lowercase labels in the bar."

page("index.html", "Home", "The user guide for Fileglow, the private and reliable file manager for Android phones and tablets.", f"""
    <p class="lbl">User guide</p>
    <h1>Fileglow</h1>
    <p class="lede">Fileglow is a file manager built on privacy first, then reliability, then simplicity. It has no ads, no account and no tracking. It never writes over your files. It is free, with one optional Pro payment for the power tools. It runs on phones and tablets.</p>
    <p><strong>New in 1.40:</strong> A chosen option shows a blue border instead of a tick, in settings and in every menu. The files access screen is clear on Android 10 and 11.</p>
    <p><strong>New in 1.38:</strong> Pro and Insider say why when Google Play has no product in your country. Where Google Play does not work, Fileglow says that purchases are not possible. We fixed a rare crash at start on some Android 16 phones. The Language page makes a name smaller to fit. It does not break a name inside a word.</p>
    <p><strong>New in 1.34:</strong> Every screen has even spacing. Cards, labels and keys sit the same distance apart everywhere.</p>
    <p><strong>New in 1.33:</strong> a Tools tab in the bar. It has duplicates, similar photos, sorting photos, mirrors, and two tiles and workspaces on one page. Each has its count (without Pro, only the plain count shows). Hints above the files show what a folder can tidy, with a switch in Settings, Files.</p>
    <p>A fuller Sort and view sheet has Date taken, Added and Length, the Gallery view, and groups by day, month, kind or first letter. There are Workspace tabs. Between two tiles you get Copy, Move, Swap or Close. On tablets the Tools cards sit in two or three columns.</p>
    <p><strong>New in 1.31:</strong> Text sizes are simpler and easier to read.</p>
    <p><strong>New in 1.30:</strong> Page titles are smaller, so more of each page fits on the screen.</p>
    <p><strong>New in 1.29:</strong> Settings is tidier. About has a page of its own. Privacy, Help and About sit at the end.</p>
    <p><strong>New in 1.28:</strong> Settings, Language: pick the language of the app, or follow the phone. Fileglow speaks 23 languages. The same choice is in the Settings of the phone, under Apps, Fileglow, Language.</p>
    <p><strong>New in 1.25:</strong> a slim Home card that shows what can go. Below it come every kind with its size, then Trash, Vault and Wi-Fi transfer, then your shares and drives. A copy that runs has Stop in the header.</p>
    <p>Choose what Home shows in Settings.</p>
    <p>Also new: song covers from the album folder and ePub covers. Find on my network for shares. Checksums in Details. Look settings with previews.</p>
    <p>Terminal themes that shade each kind of file. The vault stays open while you use it. Updates never block the screen.</p>
    <p><strong>New in 1.7:</strong> photos open in Fileglow with pinch to zoom and a swipe through the folder. One tap hands a photo to Pure Peek. A Details view has Name, Size, Modified and Kind. Tap a heading to sort. Grids come in three sizes, and a pinch changes them.</p>
    <p>Copy, move and zip finish after you leave the app. The Wi-Fi transfer PIN is out of notifications. Greek, Cyrillic, Vietnamese and more letters show in the own fonts of the app. Big folders open over Shizuku. Insider, an optional plan, brings new features first.</p>
    <p><strong>Since 1.4.23:</strong> OneDrive (Pro) and RAR5 archives. Sort, grid or list and hidden files at the top of the folder menu. Bigger layouts on tablets and 4K. Much faster copies out of archives and big folders. Zip bomb protection.</p>
    <p>The <a href="cookbook.html">cookbook</a> has short recipes. The <a href="runbook.html">runbook</a> has fixes.</p>
    <div class="keys">
      <a class="key filled" href="guide.html">Read the guide</a>
      <a class="key tonal" href="report.html">Report a bug or ask for a feature</a>
    </div>
    <ul class="shots">
      <li>{shot("home.jpg", HOME_ALT, "Home", "Storage, kinds, recent and jumps.", lazy=False)}</li>
      <li>{shot("files.jpg", FILES_ALT, "Files", "A list or a grid per folder.")}</li>
      <li>{shot("menu.jpg", MENU_ALT, "More", "Everything a folder can do.")}</li>
      <li>{shot("settings.jpg", SETTINGS_ALT, "Settings", "The last item in the bar.")}</li>
    </ul>
""")

page("guide.html", "Guide", "How to use Fileglow: Home, Files, Find and Settings, the file safety promise and the Pro tools.", f"""
    <p class="lbl">Guide</p>
    <h1>How Fileglow works</h1>

    <div class="with-shot">
      <div class="doc">
        <h2>The first start</h2>
        <p>Fileglow asks for All files access. With it, Fileglow can show, copy, move and delete your files. It uses it for nothing else. On Android 10 and older, the storage permission does the same.</p>

        <h2>Four places in the bar</h2>
        <p>The bar at the foot of the screen has four places: Home, Files, Find and Settings. Tap one to go there. Tap the one you are on to scroll back to its top. Settings is the last item. Its small pages open full screen with a Back arrow.</p>

        <h2>Home</h2>
        <p>Home starts with one slim card. The card says how much can go, or what fills the phone. It opens the trash for review. Under it come your storage and every kind of file with its size (Photos, Videos, Audio, Docs, Download and Apps). Then come Trash, Vault and Wi-Fi transfer, then your shares and drives. Then come the files you changed last under Recent, and the folders you open most under Jumps.</p>
        <p>While Fileglow copies, moves, zips or unzips, a job shows a Stop key in the header. Choose what Home shows in Settings, Home, files and trash. Folders you pin, your network shares and, with Pro, your workspaces get their own cards. A card ends in See all. See all under Recent opens the full Recent list. The trash is a row on Home too.</p>
      </div>
      {shot("home.jpg", HOME_ALT, "Home", "Storage, kinds, recent and jumps.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>Files</h2>
        <p>Files opens your storage as folders. Each folder is a list, a Details view or a grid. Fileglow sorts it by name, date, size or type. Fileglow remembers the choice for each folder. Sort and view sit in the More of the folder as Sort and view, with defaults in Settings. Show hidden files is only in Settings, Files.</p>
        <p>Sort and view has eight sorts, including Date taken, Added and Length. It has List, Compact, Details, Grid and Gallery. It has groups by Day, Month, Kind or First letter. Above the files, hint chips show what the folder can tidy. The chips are Similar, Duplicates, Sort photos and Mirror. To turn them off, open Settings, Files.</p>
        <p>Details shows Name, Size, Modified and Kind as columns, as many as the screen has room for. Tap a heading to sort by it. A grid is small, medium or large. A pinch on it steps the size. On a tablet or a phone on its side, you get columns: the folder and a preview beside it.</p>
        <p>Tap a file to open it. Fileglow shows previews of photos, videos, PDFs, music, text, code and what is inside a zip. A song shows the cover from its album folder. An ePub book shows its cover. Details also shows checksums. Calculate them, or paste the checksum that you got, and Fileglow says if the file matches.</p>
        <p>A photo on the phone opens in the viewer of Fileglow. Pinch or double tap to zoom. Swipe left and right through the photos of the folder. At the top, Open in Pure Peek hands the photo to Pure Peek, the full viewer. Get Pure Peek shows if Pure Peek is not installed. To turn the viewer off, open Settings, Files, Open photos here.</p>
        <p>To pick files, touch and hold a row, or tap the tick in the header. Tap more rows to add them.</p>
        <dl class="rows plate">
          <div><dt>On a file or picked files</dt><dd>Open with, Send to another app, Copy, Move, Rename, Zip, Unzip here, Move to the trash, Delete for good, Details, Copy the path and Pin to Home.</dd></div>
          <div><dt>Copy and move</dt><dd>Pick Copy or Move. Open the folder you want. Then tap Paste here (or Move here).</dd></div>
          <div><dt>Rename many</dt><dd>Pick several files and Rename. Use one name a line, or find and replace.</dd></div>
          <div><dt>In a folder's More</dt><dd>New folder, New text file, Select all, Sort and view, Refresh, and the Pro tools for that folder.</dd></div>
        </dl>
      </div>
      {shot("menu.jpg", MENU_ALT, "More", "What a folder can do.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>It never writes over a file</h2>
        <p>Your files can be the only copy of your photos. Safety of your files comes before everything else. All of this is free.</p>
        <dl class="rows plate">
          <div><dt>Names already here</dt><dd>When a paste meets names that are in use, Fileglow asks once: Keep both (the new ones get a number), Skip them, or Replace. Replace keeps the old file in the trash and merges folders. Fileglow offers it only on the storage of the phone itself.</dd></div>
          <div><dt>Trash and Undo</dt><dd>Move to the trash puts things in a trash on that volume. The trash keeps them for 7, 30 or 90 days (30 unless you change it). After a job, a note offers Undo. One Undo brings everything back.<br>The trash page shows a picture of each thing. Tap one to look at it without taking it out. Put everything back sends all of it home at once. Choose what to put back lets you pick (hold one to start).</dd></div>
          <div><dt>Delete for good</dt><dd>Fileglow always asks first. You cannot undo it.</dd></div>
          <div><dt>Checked copies</dt><dd>Fileglow checks a copy whole before it removes the original. One file job runs at a time.</dd></div>
          <div><dt>Leave the app</dt><dd>Copy, move, zip and unzip go on after you leave Fileglow or the screen goes off. A notice shows the job, its progress and Stop.</dd></div>
          <div><dt>A copy was cut short</dt><dd>If Fileglow closed while it copied, zipped or unzipped, the half made copy goes to the trash next time, with a note. Fileglow never touches the originals.</dd></div>
        </dl>
      </div>
      {shot("delete.jpg", DELETE_ALT, "Delete for good", "The one step that always asks.")}
    </div>

    <div class="doc">
      <h2>Find</h2>
      <p>Find, in the bar, opens the jump box. Type a few letters of a folder or file name. Folders come first. A file that Fileglow finds opens its folder with the file under the cursor. Type a folder path and Fileglow goes straight there. With Pro, Find also matches the words inside text, code and Office files.</p>

      <h2>For other apps</h2>
      <p>When another app asks you to pick a file, Fileglow can be the picker. Tap a file to hand it back, or pick several with Select. In the share sheet, Fileglow shows as Save a copy. Open a folder and Fileglow saves the shared files there, with one Undo.</p>
    </div>

    <div class="doc">
      <h2>Pro</h2>
      <p>Fileglow is free with no ads. Pro is one optional payment through Google Play. It is yours for good: no subscription and no account. These stay free: browsing, previews, copy and move with Undo, the trash, zip and unzip, renaming many files at once, Find and Save a copy. Every safety check stays free too. A Pro control has Pro under its name and opens the list below.</p>
      <dl class="rows plate">
        <div><dt>Network shares</dt><dd>Your NAS, PC or server over SMB, SFTP, FTP and WebDAV, as folders. Add one in Settings, Pro, Network shares and cloud drives. Press Try it before Save. Find on my network looks for NAS boxes and PCs on your Wi-Fi, so you do not type an address. Tap one to fill in the form. Then add your user name and password.</dd></div>
        <div><dt>Dropbox and OneDrive</dt><dd>Your Dropbox or OneDrive, as folders. You sign in on their own page. Microsoft is not yet done with its check of Fileglow. Until then, the sign in page of OneDrive says Unverified.</dd></div>
        <div><dt>Films from your shares</dt><dd>Play here plays them straight from the share, with subtitles beside the film. Or use Play in another app. Or use Fetch it whole, then open.</dd></div>
        <div><dt>Wi-Fi transfer</dt><dd>Files to and from the browser of a computer. It is off until you start it. Open the address that shows on the computer and type the PIN. The PIN shows only on the transfer page in Fileglow, never in the notification. It lets in one computer at a time. It stops on its own after 15 idle minutes, after five wrong PINs, or when you leave Wi-Fi.</dd></div>
        <div><dt>Vault</dt><dd>Files sealed with a password of 15 or more characters and hidden from other apps. The vault locks two minutes after you leave Fileglow. A vault that you made opens with its password, with or without Pro.</dd></div>
        <div><dt>Archives as folders</dt><dd>Open a zip, 7z, rar (RAR5 too) or tar as a folder, read only. Copy files out to change them. A move out of an archive makes a copy. Fileglow stops a file that unpacks to more than the free space before the phone fills.</dd></div>
        <div><dt>Search inside files</dt><dd>Find files by the words in them, from a private index on the phone.</dd></div>
        <div><dt>Two tiles</dt><dd>Two folders at once, side by side on a wide screen and stacked on a phone. Between the tiles you get Copy, Move, Swap and Close. Save the two folders as a workspace on Home. Switch between workspaces with the tabs. On a share tile, Mirror here starts a folder mirror.</dd></div>
        <div><dt>Tools tab</dt><dd>One page in the bar for duplicates, similar photos, sorting photos, mirrors, and two tiles and workspaces. Each card shows a real count. Fileglow works it out in the background. Without Pro, only the plain count shows. On tablets the cards sit in two or three columns.</dd></div>
        <div><dt>Folder mirrors</dt><dd>A phone folder that stays copied to a folder on your share, on Wi-Fi while charging. Fileglow reads back and checks each file. It never deletes anything.</dd></div>
        <div><dt>Find duplicates</dt><dd>Files with the very same bytes, checked whole, on a page of their own with a picture of each. The oldest stays unless you keep another. Compare shows a set side by side. The rest go to the trash, so Undo puts them back.</dd></div>
        <div><dt>Similar photos</dt><dd>Shots taken seconds apart that look alike, such as a burst or a few tries at one picture, even when a few pixels differ. Each set suggests its sharpest photo to keep. Fileglow chooses nothing until you tap: Choose all but the sharpest, or Keep only this on the one you like. Compare shows sharpness, time and size side by side. Photos go to the trash, so Undo puts them back.</dd></div>
        <div><dt>Sort photos</dt><dd>Fileglow puts photos into folders by where and when you took each photo, from a place list inside the app. A preview shows the folder tree first. Nothing moves until you press Sort. Put photos back, in the More of the folder, undoes it, even days later.</dd></div>
        <div><dt>App data with Shizuku</dt><dd>Android/data and obb through the Shizuku app, on Android 11 and newer. Folders of many thousand files open too.</dd></div>
      </dl>
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>Settings</h2>
        <p>Settings is the last item in the bar: cards of rows. Each row says what is set now. A row opens its own small page. The arrow at its top left takes you back. Privacy, Help and feedback and About sit at the end, after the paid rows.</p>
        <dl class="rows plate">
          <div><dt>Look</dt><dd>Follow the phone (Light by day, Dark at night) is where Fileglow starts. The other looks are Light, Dark, and Black, true black for OLED. With Phosphor or Hyprtile as your home screen, turn on Match my launcher to take its look. Or pick a ready launcher look, and fine tune the theme, picture, glass and CRT tube. The look settings open on pages that show a small preview of each choice. The terminal themes shade each kind of file in its own colour.</dd></div>
          <div><dt>Language</dt><dd>Pick the language that Fileglow speaks, or Follow the phone. The page shows what it speaks now. Words, dates and numbers follow your pick. The phone itself stays as it is.</dd></div>
          <div><dt>Home, files and trash</dt><dd>Show the verdict on Home, show tools on Home, show recent on Home, folders first, show hidden files, hints above the files, light up the places you use most, the preview column, the text size of the lists, ask before moving to the trash, how long the trash keeps things, and Open the trash.</dd></div>
          <div><dt>Pro</dt><dd>The Pro tools and the buy key, then Network shares and cloud drives, Wi-Fi transfer and Folder mirrors.</dd></div>
          <div><dt>More apps</dt><dd>Hyprtile and Phosphor, the launchers whose looks Fileglow can wear.</dd></div>
          <div><dt>Support the developer</dt><dd>If Fileglow helps you, you can support it. Insider is an optional subscription, 0.99 a month through Google Play. It pays for bug fixes and for the Dropbox and OneDrive links to keep working. Insiders get new features first. We read their requests first. They get an Insider mark in About.<br>When you subscribe, the row says thank you and opens Google Play. There you cancel at any time.</dd></div>
          <div><dt>Privacy</dt><dd>The promises as red ban chips, every permission that Fileglow holds and why, how Fileglow keeps shares and transfers safe, and the privacy policy in full.</dd></div>
          <div><dt>Help and feedback</dt><dd>This guide, the report page, the privacy policy and the credits.</dd></div>
          <div><dt>About</dt><dd>The last row, a page of its own. It shows the version. Your files go only where you send them: Fileglow has no server of its own.</dd></div>
        </dl>
      </div>
      {shot("settings.jpg", SETTINGS_ALT, "Settings", "Cards of rows that say what is set.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>Your launcher's look</h2>
        <p>Fileglow starts on Follow the phone, light by day and dark at night. It keeps the look you pick. To wear the look of your launcher, turn on Match my launcher in Settings, Look. With Hyprtile as your home screen, you get tiles with gradient borders. With Phosphor, you get a glowing terminal on true black. Or pick Light, Dark, Black or any of 84 themes.</p>
      </div>
      {shot("terminal.jpg", TERMINAL_ALT, "A terminal look", "From Phosphor, the launcher.")}
    </div>


    <div class="with-shot">
      <div class="doc">
        <h2>Privacy</h2>
        <p>Fileglow has no ads, no account, no tracking, no analytics, no crash reports and no AI. Fileglow goes online only for what you set up: your own shares and Dropbox, Wi-Fi transfer to your computer, and the Google Play purchase. Sort photos finds places with a list inside the app, so nothing about your photos goes online. Fileglow keeps share passwords encrypted with a key in the keystore of Android. Fileglow refuses an SFTP server whose key changed. Fileglow never asks for location, contacts, camera or microphone.</p>

        <h2>Accessibility</h2>
        <p>TalkBack labels are on every row. Touch targets are at least 48 dp. Everything fits at 200% text size. The text size of the lists has its own setting in Home, files and trash.</p>
      </div>
      {shot("privacy.jpg", PRIVACY_ALT, "Privacy", "Every promise and permission.")}
    </div>
""")

page("cookbook.html", "Cookbook", "Short Fileglow recipes: undo a delete, copy without writing over, connect a NAS or OneDrive, Wi-Fi transfer, duplicates, sort photos, the vault and more.", f"""
    <div class="doc">
    <p class="lbl">Cookbook</p>
    <h1>Short recipes</h1>
    <p>Each recipe takes a few taps. Recipes marked Pro need Pro. The other recipes are free.</p>

    <h2>Get back something you deleted</h2>
    <ol><li>Tap Undo in the note after the job.</li><li>If you missed it, open the trash from Home. Tap a thing to look at it.</li><li>Tap Put everything back, or tap Choose what to put back and tap the ones you want.</li></ol>

    <h2>Copy without writing over anything</h2>
    <ol><li>Pick the files, then Copy.</li><li>Open the folder you want and tap Paste here.</li><li>If a name is in use, pick Keep both. The new ones get a number.</li></ol>

    <h2>Rename a batch of photos</h2>
    <ol><li>Touch and hold one, then tap the others.</li><li>Tap Rename, then find and replace, for example IMG_ with Rome_.</li></ol>

    <h2>Open your NAS or PC (Pro)</h2>
    <ol><li>Open Settings, Pro, Network shares and cloud drives.</li><li>Pick SMB, SFTP, FTP or WebDAV. Fill in the address, user and password.</li><li>Press Try it, then Save. The share shows on Home.</li></ol>

    <h2>Connect Dropbox or OneDrive (Pro)</h2>
    <ol><li>Open Settings, Pro, Network shares and cloud drives.</li><li>Pick Dropbox or OneDrive. Sign in on its own page.</li></ol>

    <h2>Send files to a computer (Pro)</h2>
    <ol><li>Open Settings, Pro, Wi-Fi transfer, and start it.</li><li>In the browser of the computer, open the address that Fileglow shows. Type the PIN.</li><li>It stops after 15 idle minutes, or when you leave Wi-Fi.</li></ol>

    <h2>Free space from duplicates (Pro)</h2>
    <ol><li>Open a folder, then More, Find duplicates.</li><li>Check the list. The oldest copy stays. The rest go to the trash, so Undo puts them back.</li></ol>

    <h2>Keep the best shot of a burst (Pro)</h2>
    <ol><li>Open a folder, such as DCIM, then More, Similar photos.</li><li>Each set shows the sharpest photo first. Tap Compare to see them side by side.</li><li>Tap Choose all but the sharpest, or Keep only this on the one you like. Then tap Trash and tap again. Undo puts them back.</li></ol>

    <h2>Sort photos by place and date (Pro)</h2>
    <ol><li>Open DCIM or Pictures, then More, Sort photos into folders.</li><li>Look at the preview tree, then press Sort.</li><li>If you change your mind, tap More, Put photos back.</li></ol>

    <h2>Keep files in the vault (Pro)</h2>
    <ol><li>Make a vault with a password of 15 or more characters. A few words make a good password.</li><li>Move files in. The vault locks two minutes after you leave Fileglow.</li></ol>

    <h2>Keep a folder copied to your NAS (Pro)</h2>
    <ol><li>Open the folder, then More, Mirror to a share.</li><li>Pick the share folder. The mirror runs on Wi-Fi while charging. It never deletes.</li></ol>

    <h2>Change the language</h2>
    <ol><li>Open Settings, Language.</li><li>Pick a language, or Follow the phone to use the language of the phone.</li></ol>

    <h2>Wear your launcher's look</h2>
    <ol><li>Open Settings, Look.</li><li>If Phosphor or Hyprtile is your home screen, turn on Match my launcher. If not, pick a launcher look.</li></ol>

    <h2>Support Fileglow monthly</h2>
    <ol><li>Open Settings, Support the developer.</li><li>Tap Insider. Google Play shows the price and how to cancel.</li></ol>
    <p>This is optional. Insiders get new features first. We read their requests first. To manage or cancel, tap the row again.</p>
    </div>
""")

page("runbook.html", "Runbook", "When something in Fileglow goes wrong: a share that will not connect, a cut short copy, an unzip that stopped, OneDrive, search, Android/data, Pro and the subscription.", f"""
    <div class="doc">
    <p class="lbl">Runbook</p>
    <h1>When something goes wrong</h1>
    <p>This page tells you what you see, why it happens, and what fixes it. More answers are in the <a href="faq.html">questions</a>.</p>

    <h2>A share will not connect</h2>
    <p>Fileglow says why: the server was not found, it turned the connection down, or it did not answer.</p>
    <ol><li>Check the address, the port, and that sharing is on.</li><li>Make sure the server is on the same network as the phone.</li><li>Check the user name, the password and the name of the shared folder.</li><li>Fileglow refuses an SFTP server whose key changed. This is on purpose. If you reinstalled the server, remove the share and add it again.</li></ol>

    <h2>It says a share is not on a home or office network</h2>
    <p>Plain FTP, and WebDAV with HTTPS off, send the password unencrypted. Fileglow sends it only to a server at a home or office address. It never sends it across the internet or on the Wi-Fi of a cafe. A mirror to such a share runs only on the Wi-Fi of its server.</p>
    <ol><li>Turn on HTTPS for WebDAV, or FTPS, or use SFTP.</li><li>Or use the local address of the server while you are on its network.</li></ol>

    <h2>It says a copy was cut short</h2>
    <p>Fileglow closed while it copied, zipped or unzipped. The half made copy went to the trash. Fileglow did not touch the originals.</p>
    <ol><li>Copy or move again.</li></ol>

    <h2>An unzip or a copy out of an archive stopped</h2>
    <p>The file unpacks to more than the free space. Fileglow stops before the phone fills, so a zip bomb cannot harm it.</p>
    <ol><li>Free up space, or unzip to a drive with more room.</li><li>Do not open a tiny zip that says it holds gigabytes. It is not worth it.</li></ol>

    <h2>OneDrive says Unverified</h2>
    <p>Microsoft is not yet done with its check of Fileglow as a publisher. The sign in is still the own page of Microsoft.</p>
    <ol><li>Make sure the page is the sign in page of Microsoft, then go on.</li></ol>

    <h2>Search inside files misses some</h2>
    <p>The private index stops after the first 100,000 files.</p>
    <ol><li>Search from the folder you need, not from the whole phone.</li></ol>

    <h2>Android/data is empty</h2>
    <p>Android keeps it closed to file managers.</p>
    <ol><li>With Pro, install Shizuku, start it, and allow Fileglow.</li><li>Open the More of the folder, App data with Shizuku. After a restart, start Shizuku again.</li></ol>

    <h2>A mirror or Wi-Fi transfer stopped</h2>
    <p>Mirrors run on Wi-Fi while charging, about every six hours. Wi-Fi transfer stops after 15 idle minutes, five wrong PINs, or leaving Wi-Fi.</p>
    <ol><li>Tap Mirror now, or start Wi-Fi transfer again for a fresh PIN.</li></ol>

    <h2>A drive is still listed after removing it</h2>
    <p>Drives that you saved before leave the phone only when you disconnect them.</p>
    <ol><li>Open Settings, Pro, Network shares and cloud drives. Tap the drive, then Disconnect.</li></ol>

    <h2>Pro is still locked</h2>
    <ol><li>Sign in to the Play Store with the Google account that bought Pro.</li><li>Open Settings, Pro again.</li></ol>

    <h2>The subscription will not start</h2>
    <p>Insider runs through Google Play. It cannot start if the phone has no account, if the Play Store is old, or if the copy is not from Google Play.</p>
    <ol><li>Open the Play Store once and check that it has your account.</li><li>Update Fileglow and the Play Store, then try the row again.</li></ol>
    <p>To cancel, tap the same row, or open the Play Store, your profile, Payments and subscriptions.</p>
    </div>
""")

page("faq.html", "Questions", "Answers to common questions about Fileglow, and what to try when something does not work.", f"""
    <div class="doc">
    <p class="lbl">Questions</p>
    <h1>Questions and fixes</h1>

    <h2>Why does it need All files access?</h2>
    <p>Fileglow needs it to show, copy, move and delete your files. It uses it for nothing else. On Android 10 and older, the storage permission does the same.</p>

    <h2>Does Fileglow go online?</h2>
    <p>Only for what you set up: your own network shares and Dropbox, Wi-Fi transfer to your computer, and Google Play for the Pro purchase. Fileglow has no server of its own. See the <a href="privacy.html">privacy policy</a>.</p>

    <h2>I deleted something by mistake</h2>
    <p>Tap Undo in the note that shows after the job. Or open the trash from Home (or Settings, Home, files and trash, Open the trash).</p>
    <p>Then use Put everything back or Choose what to put back. Things stay there 7, 30 or 90 days, as you set. Only Delete for good skips the trash. It always asks first. Network shares have no trash, so be careful there.</p>

    <h2>It says a copy was cut short</h2>
    <p>Fileglow closed while it copied, zipped or unzipped. Fileglow put the half made copy in the trash. It did not touch the originals. You can copy or move again.</p>

    <h2>My network share will not connect</h2>
    <p>Fileglow says why in plain words. If it could not find the server, check the address. If it turned the connection down, check the address, the port, and that sharing is on. If it did not answer, check that the server is on and on the same network as the phone.</p>
    <p>Also check the user name, the password and the name of the shared folder. Fileglow refuses an SFTP server whose key changed. This is on purpose. If you reinstalled the server, remove the share and add it again.</p>

    <h2>Where are Google Drive and OneDrive?</h2>
    <p>Dropbox and OneDrive both work, with Pro. Google Drive is not in Fileglow yet.</p>

    <h2>I forgot my vault password</h2>
    <p>Nobody can open the vault without it, us included. This keeps it safe. Pick a password that you can keep: a few words make a good password.</p>

    <h2>I bought Pro but it is still locked</h2>
    <p>Fileglow checks the purchase with Google Play. Sign in to the Play Store with the Google account that bought Pro. Then open Settings, Pro again.</p>

    <h2>What is Insider?</h2>
    <p>Insider is an optional subscription, 0.99 USD or EUR a month, for those who want to help more. It pays for bug fixes and for the Dropbox and OneDrive links to keep working. Insiders get new features before everyone else (each one opens to every user on a set date).</p>
    <p>We read their bug reports and ideas first. They get an Insider mark in About with their date. Nothing free or in Pro ever moves behind it. Find it in Settings, under Support the developer. Cancel at any time in Google Play.</p>

    <h2>Sort photos made no place folders</h2>
    <p>Only photos that carry a place get a place folder. Fileglow can ask for Photo locations, only when no photo shows its place. Sort photos works on the storage of the phone itself. Copy photos there first. Put photos back, in the More of the folder, undoes a sort.</p>

    <h2>A folder mirror did not run</h2>
    <p>Mirrors run on Wi-Fi while the phone charges, about every six hours. Mirror now runs one on Wi-Fi. If Android stops a run, the next run carries on. Fileglow never deletes anything on either side.</p>

    <h2>Wi-Fi transfer stopped</h2>
    <p>It stops on its own after 15 idle minutes, after five wrong PINs, or when the phone leaves Wi-Fi. It lets in one computer at a time. Start it again for a fresh PIN.</p>

    <h2>I cannot install an app file</h2>
    <p>Fileglow does not install apps itself. Install with Android's installer opens the folder in the Files app of the phone. Tap the file there.</p>

    <h2>Android/data is empty</h2>
    <p>Android keeps it closed. With Pro, App data with Shizuku opens it on Android 11 and newer. You must install Shizuku and start it. Then allow Fileglow in its list of apps.</p>

    <h2>No launcher look</h2>
    <p>Match my launcher needs Phosphor or Hyprtile as your home screen. If you have neither, pick a ready look in Settings, Look.</p>

    </div>
""")

page("report.html", "Report a bug", "How to report a Fileglow bug or ask for a feature on GitHub.", f"""
    <div class="doc" style="max-width:none">
    <p class="lbl">Report</p>
    <h1>Report a bug or ask for a feature</h1>
    <p style="margin-top:16px">Found something broken, or have an idea? Tell us on GitHub. You need only a free GitHub account.</p>
    <div class="cards">
      <div class="card plate"><h2 class="h3">Bug report</h2><p>Something does not work, looks wrong, or crashes.</p><a class="key filled" href="{REPO}/issues/new?template=bug_report.yml">Report a bug</a></div>
      <div class="card plate"><h2 class="h3">Feature request</h2><p>Use it for a tool or for something that you want Fileglow to do.</p><a class="key tonal" href="{REPO}/issues/new?template=feature_request.yml">Ask for a feature</a></div>
    </div>
    <p id="insider" hidden><b>Insider:</b> we read your request first. The title starts with [insider] so it stands out.</p>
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
      <li>Search the <a href="{REPO}/issues">open issues</a> first. If yours is there, add a thumbs up or a comment.</li>
      <li>Check the <a href="faq.html">questions and fixes</a> page.</li>
      <li>One problem in each report makes it faster to fix.</li>
    </ul>

    <h2>What helps</h2>
    <dl class="rows plate">
      <div><dt>App version</dt><dd>Settings, About, or Android settings, Apps, Fileglow.</dd></div>
      <div><dt>Device and Android version</dt><dd>Android settings, About phone.</dd></div>
      <div><dt>Which screen or feature</dt><dd>Home, Files, Find, a file action, the trash, a share, a Pro tool, or Settings.</dd></div>
      <div><dt>Steps</dt><dd>What you did, one step per line, so we can do the same.</dd></div>
      <div><dt>Expected and actual</dt><dd>What you expected, and what happened instead.</dd></div>
      <div><dt>A picture or a recording</dt><dd>A screenshot or a short screen recording. Drag it into the form.</dd></div>
    </dl>
    <p style="margin-top:16px">Issues on GitHub are public. Before you attach a screenshot, crop or cover anything private: file names, share addresses and photos.</p>

    <h2>Other ways</h2>
    <p>Prefer not to use GitHub? Write to <span class="mail">{MAIL}</span> (<a href="mailto:{MAIL}">write an email</a>).</p>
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
