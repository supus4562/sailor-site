# Sailor website

Live at **https://usesailor.vercel.app**.

The website for the Sailor family of Discord bots (Sailor, Sailor Merchant, and later Sailor Security and Sailor Music). Plain HTML, CSS and a little JavaScript: no dependencies, no trackers, fonts hosted with the site (Fraunces and Hanken Grotesk, both SIL Open Font License). The look is a night voyage: a live canvas sea and moon on the home page (assets/js/sea.js), cool sea blues, lavender for the brand, and moon gold as the one warm light.

```
build.py        builds every page (run: python3 build.py)
index.html      home: what Sailor does, the family, speed, promises, FAQ
sailor.html     Sailor, the everyday bot
merchant.html   Sailor Merchant, the growth bot
commands.html   every command, read from ../sailor-core/sailor_core/catalog.py at build time
roadmap.html    what's next for each bot
docs.html …     Sailor Merchant docs (content lives in build.py)
privacy.html    privacy policy (edit the file; build.py only refreshes its header and footer)
terms.html      terms of service (same)
404.html        page not found
tools.html, hosting.html   moved pages that forward visitors on
assets/         css, js and images (bot avatars: assets/img/*-pfp*.webp)
```

Edit `build.py`, then run `python3 build.py` to regenerate the pages.

## Preview locally

```bash
python3 -m http.server 8765
# open http://127.0.0.1:8765
```

## Publish with GitHub Pages (free)

```bash
git init -b main
git add .
git commit -m "Sailor website"
gh repo create sailor-site --public --source=. --push
```

Then turn Pages on, either in the browser (**Settings → Pages → Deploy from a branch → `main` / `(root)`**) or with:

```bash
gh api -X POST "repos/$(gh api user -q .login)/sailor-site/pages" -f "source[branch]=main" -f "source[path]=/"
```

Your site appears at `https://<owner>.github.io/sailor-site/` after a minute or two. (Name the repo `<owner>.github.io` instead to serve from the root of `https://<owner>.github.io/`.)

## After it's live

- **Social preview:** `index.html` points `og:image` at `assets/img/og.png` with a relative path. Link previews work best with a full address, so change it to `https://<your-site>/assets/img/og.png`.
- **Custom domain (optional):** add a file named `CNAME` containing your domain, then set the DNS records GitHub shows under Settings → Pages.
- **Bot link:** the "Add to Discord" buttons use the bot's public application ID and the permissions Sailor asks for. If you ever change the permissions in the bot, change the `permissions=` number in `index.html` and `privacy.html`/`terms.html`.
- **Privacy and terms:** they're written for how Sailor works today. Read them, and have them reviewed for your country before you rely on them.
