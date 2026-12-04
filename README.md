# Vimora Studio website

Static site for **apps.manojnanjundaswamy.com**, hosted on GitHub Pages.

- `/` studio home, `/untangleart/` app page, `/untangleart/privacy/` privacy policy (use this URL in Play Console)
- `/vimoravoice/privacy/` Vimora Voice privacy policy (use this URL in Play Console); `/quickcapture/privacy/` redirects there (old working name)
- `app-ads.txt` for AdMob (publisher pub-2440043927081057). The same file is also at the root site (ManojNanjundaswamy.github.io repo).
- `CNAME` sets the custom domain. Cloudflare DNS: CNAME `apps` → `<github-username>.github.io` (DNS only, grey cloud, until GitHub issues the HTTPS certificate).

To add an app: copy `untangleart/`, change the text and icon, and add a card on `index.html`.
