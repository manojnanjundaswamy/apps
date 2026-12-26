"""Writes <app>/privacy/index.html for the Calm Classics apps and Army Towers."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIL = '<a href="mailto:support@manojnanjundaswamy.com">support@manojnanjundaswamy.com</a>'
DATE = "26 December 2026"
ADS = f"""
  <h2>Advertising (Google AdMob)</h2>
  <p>The app is free and supported by a small number of ads: a full-screen ad now and then between games (never in your first games) and optional rewarded videos you choose to watch for extra hints. Ads are provided by Google AdMob and play with the sound off. To serve, personalise, limit and measure ads and to prevent fraud, Google's Mobile Ads SDK may collect and process:</p>
  <ul class="list">
    <li>Device identifiers such as the Android advertising ID</li>
    <li>IP address (used to estimate approximate location)</li>
    <li>Information about your device and the app, and how you interact with ads</li>
    <li>Crash logs and diagnostic information about how the ads perform</li>
  </ul>
  <p>This data is collected and handled by Google under its own policies: see <a href="https://policies.google.com/technologies/partner-sites">How Google uses information from sites or apps that use its services</a> and the <a href="https://policies.google.com/privacy">Google Privacy Policy</a>. You can reset or delete your advertising ID, or opt out of personalised ads, in your device's settings (Settings → Google → Ads, or Settings → Privacy → Ads, depending on your device).</p>

  <h2>Statistics and crash reports (Google Firebase)</h2>
  <p>To understand how the app is played and to fix problems, it uses Google Analytics for Firebase and Firebase Crashlytics. They may collect:</p>
  <ul class="list">
    <li>Game events, such as starting, finishing or losing a level, using a hint, watching an optional video, opening the shop, and time played</li>
    <li>A random ID made for this installation (not your advertising ID)</li>
    <li>Information about your device and the app (model, operating system version, language, app version) and approximate location worked out from the IP address</li>
    <li>Crash logs and diagnostic information when the app stops unexpectedly</li>
  </ul>
  <p>In the EEA, the UK and Switzerland they start only if you agree in the consent message below. We look at this only as totals, to improve the app. Google processes it for us: see <a href="https://firebase.google.com/support/privacy">Privacy and Security in Firebase</a>. Statistics are kept for no longer than 14 months, crash reports for up to 90 days.</p>

  <h2>Consent</h2>
  <p>In regions where consent is required (for example the EEA, UK, Switzerland and some US states), the app shows a consent message from Google's User Messaging Platform when you first open it. You choose whether ads are personalised, and you can change your choice later from the app's Settings screen. If you do not consent, you may still see non-personalised ads. In the EEA, the UK and Switzerland the same answer decides about statistics and crash reports: without your consent, none are collected.</p>

  <h2>Purchases</h2>
  <p>The app offers one optional purchase that removes the ads. Payment is handled entirely by Google Play. We do not receive your payment details; the app only receives confirmation from Google Play that the purchase was made so it can unlock it.</p>
"""
CLASSIC_SHORT = """    <li>You don't need an account. We never ask for your name, email, contacts or photos, and the app does not use GPS or precise location.</li>
    <li>Your games, records, daily puzzles and settings are stored on your device only.</li>
    <li>The app counts how it is played (for example which levels are started and finished) and reports crashes, through Google Firebase, so we can fix problems and make it better. This is never linked to your name or email, and it does not use your advertising ID.</li>
    <li>The app shows a few ads through Google AdMob. Google may use your device's advertising ID and similar data to show and measure ads, as described below. You can remove ads with a one-time purchase.</li>
    <li>Reminders are optional, created on your device, and can be turned off at any time.</li>"""
DEVICE = """
  <h2>Information stored on your device</h2>
  <p>The app saves your games in progress, levels, daily puzzles, records, trophies and settings (such as text size and appearance) in the app's local storage on your device. This is not sent to us.</p>

  <h2>Reminders</h2>
  <p>If you allow notifications, the app can send a gentle reminder to play, for example about your daily puzzle or a game you left unfinished. Reminders are scheduled on your device from your own play history (such as the time of day you usually play); nothing is sent to us. You can change or turn them off in the app's Settings or in your device's notification settings.</p>
"""
REST = f"""
  <h2>Sharing</h2>
  <p>If you use the Share button, the app passes a short message to the app you choose. We do not sell your personal information, and we do not share it with anyone other than the service providers named in this policy.</p>

  <h2>Children</h2>
  <p>The app is intended for adults and is not directed at children. We do not knowingly collect personal information from children under 13. If you believe a child has provided us with personal information, contact us and we will delete it.</p>

  <h2 id="delete">Data retention and deletion</h2>
  <p>Your game data stays on your device until you clear the app's data or uninstall the app, which deletes it. <strong>To delete your data:</strong> in Android Settings → Apps → choose the app → Storage → Clear data (or uninstall the app). Data held by Google for advertising is retained according to Google's policies; statistics and crash reports are kept as described above. To ask about or request deletion of any data associated with your use of the app, email {MAIL}.</p>

  <h2>Security</h2>
  <p>Data sent by the Google services in the app is encrypted in transit. We collect as little as possible and use reputable providers.</p>

  <h2>Your rights</h2>
  <p>Depending on where you live, you may have rights to access, correct, delete or object to the processing of your personal information. Because we do not hold an account or profile for you, most requests are best handled through your device's ad settings or by clearing the app's data, but you can always contact us and we will help.</p>

  <h2>Changes</h2>
  <p>We may update this policy as the app changes. We will post the new version on this page and update the effective date above.</p>

  <h2>Contact</h2>
  <p>Vimora Studio<br>{MAIL}</p>
"""
ARMY = (f"""
  <h2>The short version</h2>
  <ul class="list">
    <li>You don't need an account. We never ask for your name, email, contacts or photos, and the app does not use GPS or precise location.</li>
    <li>Your campaign progress, coins, stars and settings are stored on your device only. The game itself works offline.</li>
    <li>The app counts how it is played (for example which levels are started and finished) and reports crashes, through Google Firebase, so we can fix problems and make it better. This is never linked to your name or email, and it does not use your advertising ID.</li>
    <li>The app shows a few ads through Google AdMob. Google may use your device's advertising ID and similar data to show and measure ads, as described below. You can remove the full-screen ads with a one-time purchase.</li>
    <li>Reminders are optional, created on your device, and can be turned off at any time.</li>
  </ul>

  <h2>Information stored on your device</h2>
  <p>The app saves your campaign progress, coins, stars, upgrades and settings in the app's local storage on your device. This is not sent to us.</p>

  <h2>Reminders</h2>
  <p>If you say yes to them, the app can send a short reminder, for example about the daily battle or your streak. Reminders are planned on your device from your own play history (such as the time of day you usually play); nothing is sent to us. You can turn them off in the app's Settings or in your device's notification settings.</p>
""" + ADS + REST).replace("a full-screen ad now and then between games (never in your first games) and optional rewarded videos you choose to watch for extra hints", "a full-screen ad now and then after a battle you won (never in your first levels and never during a battle) and optional rewarded videos you choose to watch for coins"
).replace("one optional purchase that removes the ads.", "optional purchases: one that removes the full-screen ads, a starter pack, and packs of in-game coins."
).replace("If you use the Share button, the app passes a short message to the app you choose. ", "")
APPS = {
    "mahjong": ("Mahjong for Seniors: Big Tiles", "Mahjong"),
    "solitaire": ("Klondike Solitaire for Seniors", "Solitaire"),
    "sudoku": ("Sudoku Large Print - Easy", "Sudoku"),
    "wordsearch": ("Word Search: Large Print Easy", "Word Search"),
    "armytowers": ("Army Towers: Real War Strategy", "Army Towers"),
    "sandjam": ("Sand Jam: Color Sort Puzzle", "Sand Jam"),
}
for slug, (full, short) in APPS.items():
    body = ARMY if slug == "armytowers" else f"\n  <h2>The short version</h2>\n  <ul class=\"list\">\n{CLASSIC_SHORT}\n  </ul>\n{DEVICE}{ADS}{REST}"
    if slug == "sandjam":
        body = (body.replace("<p>The app offers one optional purchase that removes the ads.", "<p>The app offers optional purchases: one that removes the full-screen ads, and packs of in-game coins.")
                .replace("optional rewarded videos you choose to watch for extra hints", "optional rewarded videos you choose to watch for coins, extra road spaces or extra boosters")
                .replace("You can remove ads with a one-time purchase.", "You can remove the full-screen ads with a one-time purchase.")
                .replace("games in progress, levels, daily puzzles, records, trophies and settings (such as text size and appearance)", "level progress, coins, boosters, your gallery of finished paintings and settings"))
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Privacy Policy · {short}</title>
<meta name="description" content="Privacy policy for {full} by Vimora Studio.">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="/">Vimora Studio</a>
  <nav><a href="/">All apps</a><a href="mailto:support@manojnanjundaswamy.com">Contact</a></nav>
</div></header>

<main class="wrap doc">
  <h1>Privacy Policy</h1>
  <p class="meta">{full} · Effective {DATE}</p>

  <p>This policy explains what information the {full} app ("the app") uses, why, and the choices you have. The app is made by Vimora Studio ("we", "us"), an independent developer. Contact: {MAIL}.</p>
{body}</main>

<footer><div class="wrap">
  © 2026 Vimora Studio · <a href="/">All apps</a>
</div></footer>
</body>
</html>
"""
    os.makedirs(os.path.join(ROOT, slug, "privacy"), exist_ok=True)
    open(os.path.join(ROOT, slug, "privacy", "index.html"), "w", encoding="utf-8", newline="\n").write(html)
    print("wrote", slug)
