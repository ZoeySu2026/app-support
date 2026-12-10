"""英文版隱私政策，附在中文版同一頁下方。

為什麼不另開 /en/：審核員不會去找。同一頁往下捲就看得到，
ASC 也只需要填一個 URL。

由 build.py 在產完中文頁之後呼叫 append_all()。
"""

COMMON_HEAD = """  <h2>In short</h2>
  <p><strong>This app does not collect, upload or share any personal data.</strong>
  No account, no ads, no analytics.</p>

  <h2>What we do not collect</h2>
  <ul>
    <li>No sign-up and no login</li>
    <li>No name, email, phone number or any contact information</li>
    <li>No location and no contacts</li>
    <li>No third-party analytics or advertising SDKs, and no ads inside the app</li>
    <li>We do not track you and we do not share data with anyone</li>
  </ul>"""

APPS = {
    "wordparty": {
        "name": "Word Party",
        "updated": "September 29, 2026",
        "full": """  <h2>In short</h2>
  <p>Word Party has <strong>no accounts, no ads and no tracking</strong>. To let you play live against other players,
  the app sends a <strong>randomly generated device code</strong>, the <strong>nickname</strong> you choose and your
  <strong>answers</strong> to our game server. The words you save stay on your phone.</p>

  <h2>Data sent to the game server</h2>
  <ul>
    <li><strong>Random device code</strong>, created on your phone the first time you open the app, used to recognise matches from the same phone. It is not Apple's advertising identifier and cannot be used to identify you.</li>
    <li><strong>Nickname and chosen character</strong>, shown to the other players in your match.</li>
    <li><strong>Answers and scores</strong>: which option you picked, how long you took, your points and rank, used for live scoring and the results screen.</li>
    <li><strong>A list of words you often miss</strong> (up to 50), used only to choose questions for that match and <strong>not stored</strong>.</li>
  </ul>
  <p>The server may keep the device code, nickname and match results for scoring, rankings and abuse prevention, for no longer than 12 months.</p>

  <h2>Data that stays on your phone</h2>
  <p>Your saved words and their right/wrong counts, nickname, character, XP, language and theme settings, and cached pronunciations. None of this is uploaded; deleting the app removes it.</p>

  <h2>Third-party services</h2>
  <ul>
    <li>The game server is hosted by Railway.</li>
    <li>The server uses Sentry to record program errors. Error reports may include technical connection details such as an IP address and are used only for debugging.</li>
    <li>For pronunciation, the app looks up the English word on the public dictionary service dictionaryapi.dev and falls back to the iPhone's built-in voice. Only the word itself is sent.</li>
  </ul>
  <p>The app uses no advertising or analytics SDKs, does not track you across other apps or websites, and does not sell or share data.</p>

  <h2>What other players see</h2>
  <p>Players in the same match see your nickname, character, answer status (answered, right or wrong) and score. Nicknames pass a profanity filter.</p>

  <h2>Deleting your data</h2>
  <p>Deleting the app removes everything on your phone. To delete match records on the server, email us the nickname you used and roughly when you played; we will handle it within 7 days.</p>

  <h2>Children</h2>
  <p>The app is rated 4+ and asks for no contact information. Parents with questions about a child's data can email us and we will help delete it.</p>

  <h2>Changes to this policy</h2>
  <p>If this policy changes, this page and the date above will be updated.</p>

  <h2>Contact</h2>
  <p>Developer: Yi-Jou Su &middot; Email <a href="mailto:zoey.meala@gmail.com">zoey.meala@gmail.com</a></p>""",
    },
    "wordrun": {
        "name": "Campfire Town &middot; Word Runner",
        "sections": [
            ("Where your progress is stored",
             "<p>Level stars, coins, unlocked characters, learned words and review schedules are stored on "
             "your device and synced to <strong>your own iCloud account</strong> through Apple's key-value "
             "store. This data belongs to you — the developer cannot read or modify it. You can turn iCloud "
             "off for this app in Settings; the game still works fully offline.</p>"),
            ("Network",
             "<p>All words, audio and 3D models are bundled with the app, which is fully playable offline. "
             "The only network activity is syncing your own progress with Apple's iCloud.</p>"),
            ("Payments",
             "<p>This app is completely free. No in-app purchases, no subscriptions, no ads.</p>"),
        ],
    },
    "forklift": {
        "name": "Forklift Operator Exam Prep",
        "sections": [
            ("Where your study data is stored",
             "<p>Answer history, review scheduling, streaks and your exam date are stored in your device's "
             "local preferences. This data never leaves your device and we cannot access it. Deleting the app "
             "removes everything; the in-app &ldquo;Clear all progress&rdquo; does the same.</p>"),
            ("Purchases",
             "<p>The full unlock is a one-time non-consumable purchase processed by Apple. We never receive "
             "or store your payment information. The app only records a single flag: whether it is unlocked.</p>"),
            ("Notifications",
             "<p>If you set an exam date, the app schedules local notifications on your device. They do not "
             "pass through any server and can be disabled at any time.</p>"),
            ("Unofficial study tool",
             "<p>This app is an unofficial study tool. Questions are compiled from publicly available exam "
             "reference materials and the explanations are written by us, for practice only. Where anything "
             "differs from the latest official announcement, the official announcement prevails.</p>"),
        ],
    },
    "quitcat": {
        "name": "One Cup Less",
        "sections": [
            ("Where your records are stored",
             "<p>Your drink log, settings and statistics are stored entirely on your device. They never leave "
             "your phone and we cannot access them.</p>"),
            ("Purchases",
             "<p>Pro is a one-time non-consumable purchase processed by Apple. We never receive or store your "
             "payment information. Pro unlocks cosmetics and extended statistics only — no core feature is "
             "locked behind it.</p>"),
            ("Notifications",
             "<p>Reminders are local notifications scheduled on your device. No server is involved and they "
             "can be disabled at any time.</p>"),
            ("Not medical advice",
             "<p>Sugar amounts shown in this app are estimates intended for self-awareness only. They do not "
             "constitute medical or nutritional advice. Please consult a professional for health concerns.</p>"),
        ],
    },
    "slate": {
        "name": "Slate — Prompter Camera",
        "sections": [
            ("Where your videos and scripts are stored",
             "<p>Recorded videos and the scripts you write stay on your device. Nothing is uploaded to any "
             "server and we cannot access them.</p>"),
            ("Speech recognition",
             "<p>The prompter uses Apple's <strong>on-device</strong> speech recognition to follow your "
             "position in your own script. Your voice never leaves the phone, is never recorded for us, and "
             "is never transmitted to anyone.</p>"),
            ("Camera and microphone",
             "<p>Used only while you are recording. Nothing is captured in the background.</p>"),
            ("Photo library",
             "<p>The app writes to your photo library only when you explicitly choose to export a clip. "
             "It never reads other content in your library.</p>"),
            ("Payments",
             "<p>This app is completely free. No in-app purchases, no subscriptions, no ads.</p>"),
        ],
    },
    "medalarm": {
        "name": "MedAlarm",
        "sections": [
            ("Where your medication data is stored",
             "<p><strong>Your medication records stay on this device.</strong> Medication names, dosages, "
             "schedules and logs are kept in the app's local database. Nothing is uploaded, nothing is "
             "shared, and the developer cannot read them.</p>"),
            ("Not medical advice",
             "<p>This app is a reminder and logging tool. It does not provide diagnosis, prescriptions or "
             "medical advice, and it does not interpret any values you enter. Follow your doctor's or "
             "pharmacist's instructions for any medication changes.</p>"),
            ("Notifications",
             "<p>Medication reminders are scheduled locally on your device, including through iOS alarms. "
             "They do not pass through any server and can be disabled at any time.</p>"),
            ("Sharing a summary",
             "<p>The visit summary is shared only when you choose to send it, through the sharing app you "
             "pick. We are not involved in that transfer and receive nothing.</p>"),
        ],
    },
}
APPS["crane"] = dict(APPS["forklift"], name="Overhead Crane Operator Exam Prep")

APPS["poste"] = {
    "name": "Posté",
    "sections": [
        ("Photo library",
         "<p>Through the system photo picker the app reads only the photos and videos <strong>you pick</strong>. "
         "Saving asks only for “Add Photos” access; the app never reads or scans the rest of your library.</p>"),
        ("Date and location in photo metadata (EXIF)",
         "<p>Used to name your works automatically (place or date). Coordinates are converted to a place name "
         "through <strong>Apple's geocoding service</strong>, an iOS system feature. Posté has no servers "
         "of its own and never stores or transmits coordinates. You can rename works anytime.</p>"),
        ("Motion sensors",
         "<p>Tilting the phone moves the light on the glass. Used live on device, never stored.</p>"),
        ("Data kept on your device",
         "<p>Drafts, works and preferences live in the app's sandbox. Deleting the app deletes them; "
         "you can also delete works individually inside the app.</p>"),
        ("Payments and subscriptions",
         "<p>Posté Pro is offered as a monthly or quarterly auto-renewing subscription or a one-time lifetime purchase. "
         "All payments are handled by the <strong>Apple App Store</strong>; we never receive your name, card or payment details — "
         "only Apple's confirmation of whether a purchase is active. Cancel anytime in Settings › your name › Subscriptions. No ads.</p>"),
    ],
}


APPS["wrapt"] = {
    "name": "Wrapt",
    "updated": "October 2026",
    "sections": [
        ("Photo library",
         "<p>The app reads only the photos and videos <strong>you pick</strong>, and writes your work back to your "
         "library only when you tap save. It never scans the rest of your library.</p>"),
        ("Photo and video processing",
         "<p>Finding the subject (people, pets, food and more) uses Apple's built-in Vision framework and runs "
         "<strong>entirely on your device</strong>. Your photos, videos and analysis results never leave your phone "
         "and we cannot access them.</p>"),
        ("Font downloads",
         "<p>Some fonts are downloaded from Apple's font service, an iOS system feature. No photos, text or personal "
         "data are sent with that request.</p>"),
        ("Data kept on your device",
         "<p>Your text, preferences and saved styles live in the app's sandbox. Deleting the app deletes them.</p>"),
        ("Purchases and subscriptions",
         "<p>Wrapt Pro is offered as a one-time purchase, a monthly subscription or a 3-month subscription, all processed "
         "by the <strong>Apple App Store</strong>. We never receive your name, card or payment details — only Apple's "
         "verification of whether Pro has been purchased. Subscriptions renew automatically and can be cancelled any "
         "time in iPhone Settings &rarr; your name &rarr; Subscriptions.</p>"),
    ],
}


APPS["fenpai"] = {
    "name": "Sortcam",
    "updated": "October 2026",
    "sections": [
        ("Camera and microphone",
         "<p>The camera is used to take photos and videos. The microphone is used only while <strong>recording video</strong>. "
         "Everything you capture stays on your phone.</p>"),
        ("Location",
         "<p>Only cameras where you turn on “Record location” (such as Travel) read your location at the moment you shoot, "
         "to sort photos by place. Locations stay on your phone. Turning coordinates into place names uses Apple's map "
         "service (an iOS feature); no photos are sent.</p>"),
        ("Text recognition",
         "<p>Reading receipt totals and searching text in photos use Apple's built-in Vision framework and run "
         "<strong>entirely on your device</strong>.</p>"),
        ("Photos app",
         "<p>The app accesses the Photos app only when you save to Photos, turn on “Also save to Photos”, or pick photos to add. "
         "It never scans your library.</p>"),
        ("Backups",
         "<p>A backup is a folder you save yourself in the Files app, wherever you choose. We have no servers and cannot see it.</p>"),
        ("Purchases and subscriptions",
         "<p>Sortcam Pro is offered as a monthly subscription, a 3-month subscription or a lifetime purchase, all processed by "
         "the <strong>Apple App Store</strong>. We never receive your name, card or payment details — only Apple's verification "
         "of whether Pro has been purchased. Subscriptions renew automatically and can be cancelled any time in iPhone "
         "Settings &rarr; your name &rarr; Subscriptions.</p>"),
    ],
}


APPS["zhuzi"] = {
    "name": "The Pets in My Photos",
    "updated": "November 2026",
    "sections": [
        ("Photo library",
         "<p>The app asks for read and write access to Photos. <strong>Reading</strong> is used only to find photos "
         "with animals in them. <strong>Writing</strong> happens only when you tap save on an image you made, or when "
         "you choose sample mode (which saves 16 sample photos into an album named “相簿裡的毛孩們範例” that you can delete).</p>"),
        ("Photo analysis",
         "<p>Animal detection, subject cut-outs, classification and picking the best shots use Apple's built-in Vision "
         "framework and run <strong>entirely on your device</strong>. Photos and analysis results never leave your phone. "
         "The app has no servers and we cannot see your photos.</p>"),
        ("Camera and microphone (optional)",
         "<p>The camera is used only in the Pet Camera. The microphone is used only to record you calling your pet's name, "
         "played back to get its attention. Both are optional and recordings stay on your phone.</p>"),
        ("Notifications",
         "<p>Birthday and year-review reminders are local notifications scheduled on your phone; no server is involved.</p>"),
        ("Data kept on your device",
         "<p>Scan results, pet names, the dex and settings are stored only in the app's sandbox and in a shared App Group "
         "container used by the widget. Deleting the app deletes them. If you use iCloud or computer backups, iOS backups "
         "may include this app data according to your own backup settings.</p>"),
        ("Payments",
         "<p>Version 1.0 has no in-app purchases, no subscriptions and no ads.</p>"),
    ],
}


APPS["zidong"] = {
    "name": "Kinetype (字動)",
    "updated": "November 2026",
    # 含匿名使用統計，完整照抄線上版；改這裡要同步 build.py 的 zidong["privacy_full"]
    "full": '  <h2>In short</h2>\n  <p><strong>This app does not collect, upload or share any personal data.</strong>\n  No account, no ads, no third-party analytics. Your photos, videos and the text you type never leave your phone.\n  The app only sends <strong>anonymous usage statistics</strong> (such as which template or effect was used, or which export format was chosen) to help improve it — see “Anonymous usage statistics” below.</p>\n\n  <h2>What we do not collect</h2>\n  <ul>\n    <li>No sign-up and no login</li>\n    <li>No name, email, phone number or any contact information</li>\n    <li>No location and no contacts</li>\n    <li>No third-party analytics or advertising SDKs, and no ads inside the app</li>\n    <li>No advertising identifier (IDFA) and no tracking across apps or websites</li>\n    <li>We do not track you and we do not share data with anyone</li>\n  </ul>\n\n  <h2>Anonymous usage statistics</h2>\n<p>To learn which features work and where people get stuck, the app sends anonymous events to our own server (Cloudflare):</p>\n<ul>\n  <li>A random ID generated by the app when it is first opened (not an advertising ID and not linked to your Apple Account; deleting the app removes it)</li>\n  <li>App version, system language, region setting and device model</li>\n  <li>Which features were used and how often, such as opening the app, choosing “shop / personal” and an industry category, which template was opened, which text effect was picked, which kind of sticker was added, whether a photo or a video was used (kind and rough length only), which export format and aspect ratio were used and whether it had a watermark, how often a calendar reminder repeats (daily / weekly / monthly), seeing the Pro page, which plan was tapped, whether a purchase completed, restoring purchases, and error codes such as a failed export</li>\n</ul>\n<p><strong>Never sent:</strong> photos, videos, any text you type (headlines, subtitles, shop name, @handle or anniversary names), file names, logos, your name, Apple Account, payment details or location. The server does not log IP addresses, events are deleted automatically after 180 days, and they are used only to improve this app — never shared with third parties and never used for advertising or tracking.</p>\n\n  <h2>Photos and videos</h2>\n<p>Only the photos or videos you pick with the system photo picker are copied into the app as backgrounds; the app <strong>never reads or scans your photo library</strong>. Your work is written to Photos only when you tap save (add-only permission).</p>\n\n  <h2>On-device processing</h2>\n<p>Text animations, photo and video backgrounds and video export all run <strong>on your device</strong>. A few templates use Apple\'s built-in Vision framework on device to find the main subject of a photo; results never leave the phone. Your photos, videos and text are never uploaded and we cannot see them.</p>\n\n  <h2>Notifications</h2>\n<p>Reminders for recurring posts, seasonal dates and anniversaries are <strong>local notifications</strong> scheduled on your phone; no server is involved. Notification permission is optional.</p>\n\n  <h2>Data kept on your device</h2>\n<p>Your works, imported media, brand kit (shop name, @handle, logo, colours), reminders and preferences live only in the app\'s sandbox. Deleting the app deletes them. If you use iCloud or computer backups, iOS backups may include this app data according to your own settings.</p>\n\n  <h2>Purchases and subscriptions</h2>\n<p>Kinetype Pro is offered as a monthly subscription, a yearly subscription or a one-time lifetime purchase, all processed by the <strong>Apple App Store</strong>. We never receive your name, card or payment details — only Apple\'s verification of whether Pro has been purchased. Subscriptions renew automatically and can be cancelled any time in iPhone Settings &rarr; your name &rarr; Subscriptions.</p>\n\n  <h2>Children</h2>\n  <p>This app is rated 4+. The anonymous usage statistics contain nothing that identifies a person, so no personal data is collected from children.</p>\n\n  <h2>Changes to this policy</h2>\n  <p>If this policy changes, this page and the date above will be updated.</p>\n\n  <h2>Contact</h2>\n  <p>Questions? Email <a href="mailto:zoey.meala@gmail.com">zoey.meala@gmail.com</a></p>',
}


def _tail(email):
    return (
        "  <h2>Children</h2>\n"
        "  <p>This app is rated 4+. Because it collects no data at all, it collects no data from "
        "children either.</p>\n\n"
        "  <h2>Changes to this policy</h2>\n"
        "  <p>If this policy changes, this page and the date above will be updated.</p>\n\n"
        "  <h2>Contact</h2>\n"
        f'  <p>Questions? Email <a href="mailto:{email}">{email}</a></p>'
    )


def block(slug, email):
    """產生要插進中文頁下方的英文區塊。"""
    app = APPS[slug]
    parts = [
        '  <hr style="margin:44px 0 30px;border:0;border-top:1px solid rgba(139,148,168,.3)">',
        '  <p style="color:#8b94a8;font-size:.85rem;margin:0 0 20px">English version</p>',
        '  <h1 style="font-size:1.35rem;margin:0 0 4px">Privacy Policy</h1>',
        f'  <p class="sub">{app["name"]} &middot; Last updated: {app.get("updated", "September 2026")}</p>',
    ]
    if app.get("full"):
        # 有自己完整政策的 App（例如單字派對有連線對戰，不能套用「完全不收集」的共通開頭）
        parts.append(app["full"])
        return "\n\n".join(parts)
    parts.append(COMMON_HEAD)
    for heading, body in app["sections"]:
        parts.append(f"  <h2>{heading}</h2>\n{body}")
    parts.append(_tail(email))
    return "\n\n".join(parts)


# ── 英文支援頁（附在中文 index.html 同一頁下方）──────────────────
SUPPORT = {
    "zidong": ("Kinetype", [
        ("What does Kinetype do?",
         "<p>Type a line, swipe to try text effects (split-flap, slot-machine numbers, marquee, stamps, menu reveals and more), "
         "and export it as an animated post, story, Reel, GIF, or a loop for the tablet or TV in your shop. "
         "Shops get ready-made templates for sold out, closed today, menus and deals, plus seasonal dates and calendar reminders; "
         "for personal use there are birthday, travel and mood templates.</p>"),
        ("Are my photos and videos uploaded?",
         "<p>No. Text animation, photo and video backgrounds and export all happen on your phone. There is no account.</p>"),
        ("What's the difference between Free and Pro?",
         "<p>Free includes a set of effects and templates, with a small watermark in the corner. Pro unlocks every effect and texture, "
         "removes the watermark, allows longer videos, transparent exports, custom colours, your logo and more scenes in a sequence. "
         "You can preview Pro effects in the editor; Pro is only needed <strong>when you export</strong>.</p>"),
        ("How can I buy Pro?",
         "<p>Monthly, yearly or a one-time lifetime purchase — all three unlock exactly the same features. "
         "Monthly and yearly renew automatically.</p>"),
        ("I changed phones or reinstalled. How do I get Pro back?",
         "<p>Sign in to the App Store with the same Apple Account, then tap “Restore Purchases” on the Pro page or in the My Shop / Me tab.</p>"),
        ("How do I cancel a subscription?",
         "<p>iPhone Settings &rarr; your name &rarr; Subscriptions &rarr; Kinetype &rarr; Cancel. Pro stays active until the end of the current period; "
         "cancel at least 24 hours before renewal to avoid the next charge. We can't cancel or refund for you — "
         "refunds are requested from Apple at reportaproblem.apple.com.</p>"),
        ("Calendar reminders don't show up",
         "<p>Reminders are local notifications. Check iPhone Settings &rarr; Notifications &rarr; Kinetype. "
         "If the Calendar tab says notifications are off, tap “Turn on” next to it.</p>"),
        ("Where are my exports saved?",
         "<p>In the Photos app. The first time, iOS asks for add-only access (the app can't read your library). "
         "Transparent PNG / MOV files can be overlaid on videos in any editing app.</p>"),
        ("Playing on a shop screen",
         "<p>Make a 16:9 design and choose “Shop display” on the export screen. Your phone or iPad loops it full-screen and won't go to sleep. "
         "Tap the screen, then Close, to stop.</p>"),
        ("Exporting is slow or stops",
         "<p>Export time grows with video length and resolution. Stay in the app, keep the screen unlocked and make sure there's free storage.</p>"),
    ]),
}


def append_support(root, email):
    """把英文 FAQ 插進 SUPPORT 列出的 App 的 index.html（在 <footer> 之前）。"""
    n = 0
    for slug, (name, items) in SUPPORT.items():
        f = root / slug / "index.html"
        if not f.exists():
            continue
        t = f.read_text()
        if "English version" in t:
            continue
        parts = ['  <hr style="margin:44px 0 30px;border:0;border-top:1px solid rgba(139,148,168,.3)">',
                 '  <p style="color:#8b94a8;font-size:.85rem;margin:0 0 20px">English version</p>',
                 f'  <h1 style="font-size:1.35rem;margin:0 0 4px" lang="en">{name} — Support</h1>']
        parts += [f'  <h2 lang="en">{h}</h2>\n{b}' for h, b in items]
        parts += ['  <h2 lang="en">Still stuck?</h2>',
                  f'  <p lang="en">Email <a href="mailto:{email}">{email}</a> — we usually reply within one or two business days.</p>',
                  '  <p lang="en"><a href="privacy.html">Privacy Policy (English below the Chinese version)</a></p>']
        t = t.replace("  <footer>", "\n\n".join(parts) + "\n\n  <footer>", 1)
        f.write_text(t)
        n += 1
    return n


def append_all(root, email):
    """把英文區塊插進每一支的 privacy.html（在 <footer> 之前）。"""
    n = 0
    for slug in APPS:
        f = root / slug / "privacy.html"
        if not f.exists():
            continue
        t = f.read_text()
        if "English version" in t:
            continue
        t = t.replace("  <footer>", block(slug, email) + "\n\n  <footer>", 1)
        f.write_text(t)
        n += 1
    return n
