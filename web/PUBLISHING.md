# Publishing proda-sa.com: one approved method (Shady, 26 Dec 2026)

The ONLY way to change proda-sa.com is a push to `main` of the private repo `archshadyyasser-create/proda-site`. Netlify publishes its `public/` folder by itself.

If a chat, task, note or older file says otherwise, STOP and use this method. Never deploy to the proda-sa.com Netlify project directly: no zip, no drag and drop, no manifest/API deploy (bb-api), no `deploy-tmp-*` branch. A direct deploy is wiped by the next push, and it can wipe pages that are live now.

Steps:
1. Attach `archshadyyasser-create/proda-site` with push access (add_repo, access "push"), clone, and pull the latest `main`.
2. Edit files under `public/` only. Never replace the whole folder with an older copy.
3. Check before pushing: `public/proposals/` still there (client links), and `data-netlify="true"` still on the form in `public/index.html` and `public/ar/index.html`.
4. Publish only what Shady approved, batched: each production deploy uses about 15 Netlify credits. For notes that change nothing on the site, put `[skip netlify]` in the commit message.
5. After the push, open the changed pages on proda-sa.com and confirm there is no 404.

If the repo cannot be reached, tell Shady. Do not fall back to a direct upload.
The architects and weddings subdomains are separate Netlify projects and are not covered here.
