# Router Mate website

The website for the Router Mate Android app: app intro, features,
screenshots, supported routers, Premium, FAQ, privacy policy and terms of use.
Plain HTML, CSS and JavaScript, no build step. Hosted free on GitHub Pages.

| Page | File |
|---|---|
| Home | `index.html` |
| Privacy policy | `privacy.html` (generated, don't edit by hand) |
| Terms of Use | `terms.html` (generated, don't edit by hand) |

Images are in `assets/`: the hero phones and gallery screenshots were made
from the store screenshots in `../routermate-docs/store-assets/screenshots`,
the icons and share image from the icon and feature graphic there.

## Preview on your computer

```bash
python3 -m http.server 8765
```

Then open http://localhost:8765

## Publish on GitHub Pages (first time)

1. In the GitHub organization (the same one as the Dairy Bill Book site),
   create a **public** repository, e.g. `router-mate`.
2. In this folder:
   ```bash
   git init
   git add .
   git commit -m "Website"
   git branch -M main
   git remote add origin https://github.com/apps-hubs/router-mate.git
   git push -u origin main
   ```
3. On GitHub: **Settings → Pages → Build and deployment → Source: Deploy from a branch**,
   branch **main**, folder **/ (root)**, then **Save**.
4. After a minute the site is live at `https://apps-hubs.github.io/router-mate/`.

## Update the site later

Edit files, then:

```bash
git add .
git commit -m "Describe the change"
git push
```

GitHub Pages republishes within a minute or two.

## When the privacy policy changes

`content/PRIVACY.md` and `content/TERMS.md` are the sources of the privacy
and terms pages. After editing either:

```bash
python3 tools/build_docs.py
```

then commit and push. The privacy page URL never changes, so Play Console
does not need updating.

## Play Console links

- Privacy policy: `https://apps-hubs.github.io/router-mate/privacy.html`
- Website: `https://apps-hubs.github.io/router-mate/`

The app's own Premium page links to the privacy policy too
(`AppLinks.privacyPolicy` in `huawei_router_app/lib/config/app_links.dart`);
update it to the new address once the site is live.

## Wording rules

No router brand names anywhere (title, text, images, alt text): the earlier
app was suspended on Google Play for impersonation. Describe compatibility
by model number only (EG8145V5, HS8145C5, ...).
