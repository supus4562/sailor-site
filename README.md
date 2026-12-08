# Sailor website

Live at **https://usesailor.vercel.app**.

The landing page for the Sailor Discord bot. Plain HTML, CSS and a tiny bit of JavaScript: no build step, no dependencies, no trackers.

```
index.html     the landing page (hero, features, how it works, ranking, graphs, commands, FAQ)
privacy.html   privacy policy
terms.html     terms of service
404.html       page not found
assets/        css, js, and images (emoji, sample graphs, social preview)
.nojekyll      tells GitHub Pages to serve the files as they are
```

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
