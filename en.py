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
    "name": "Zidong (字動)",
    "updated": "November 2026",
    "sections": [
        ("Photos and videos",
         "<p>Only the photos or videos you pick with the system photo picker are copied into the app as backgrounds; "
         "the app <strong>never reads or scans your photo library</strong>. Your work is written to Photos only when you tap save "
         "(add-only permission).</p>"),
        ("On-device processing",
         "<p>Text animations, photo and video backgrounds and video export all run <strong>on your device</strong>. "
         "A few templates use Apple's built-in Vision framework on device to find the main subject of a photo; results never leave the phone. "
         "Your photos, videos and text are never uploaded and we cannot see them.</p>"),
        ("Notifications",
         "<p>Reminders for recurring posts, seasonal dates and anniversaries are <strong>local notifications</strong> scheduled on your phone; "
         "no server is involved. Notification permission is optional.</p>"),
        ("Data kept on your device",
         "<p>Your works, imported media, brand kit (shop name, @handle, logo, colours), reminders and preferences live only in the app's sandbox. "
         "Deleting the app deletes them. If you use iCloud or computer backups, iOS backups may include this app data according to your own settings.</p>"),
        ("Purchases and subscriptions",
         "<p>Zidong Pro is offered as a monthly subscription, a yearly subscription or a one-time lifetime purchase, all processed by "
         "the <strong>Apple App Store</strong>. We never receive your name, card or payment details — only Apple's verification "
         "of whether Pro has been purchased. Subscriptions renew automatically and can be cancelled any time in iPhone "
         "Settings &rarr; your name &rarr; Subscriptions.</p>"),
    ],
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
