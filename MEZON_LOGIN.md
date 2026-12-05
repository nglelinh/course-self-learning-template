# Login with Mezon on Cloudflare Pages

Courses made from this template are hosted on **Cloudflare Pages** with "Login with Mezon" and a page gate
(Pages Functions in `functions/`). GitHub Pages is not used.
Mezon guide: <https://mezon.ai/docs/developer/oauth2/authorization-code-flow/>
(claims: <https://mezon.ai/docs/developer/oauth2/claims-and-id-tokens/>).

## Checklist for a new course

1. **Config:** in `_config.yml` set `baseurl` (only used for local `jekyll serve`), title etc.; in `_config.cloudflare.yml`
   set `url: "https://<project>.pages.dev"`. The Pages project name defaults to the GitHub repo name; to use another
   name set the repo variable `CF_PAGES_PROJECT` (Settings -> Secrets and variables -> Actions -> Variables).
2. **Create the Pages project** (direct upload; needs `npx wrangler login` once on the machine):
   `npx wrangler pages project create <project> --production-branch main`
   Check the domain it prints; if Cloudflare added a suffix, use that domain everywhere below.
3. **Pages secrets** (production), values via stdin, never on the command line or in git:
   `MEZON_CLIENT_ID`, `MEZON_CLIENT_SECRET` (same Mezon app as the other courses) and a new `SESSION_SECRET` per site:
   ```bash
   npx wrangler pages secret put MEZON_CLIENT_ID --project-name <project>       # paste when prompted
   npx wrangler pages secret put MEZON_CLIENT_SECRET --project-name <project>
   openssl rand -base64 48 | tr -d '\n' | npx wrangler pages secret put SESSION_SECRET --project-name <project>
   ```
   (`scripts/mezon/secrets.sh <project>` does the same from chmod-600 files in `~/.mezon-setup-tmp/`: `cid`, `cs`.)
4. **Repo secrets** for the deploy workflow: `CLOUDFLARE_API_TOKEN` (Cloudflare API token with "Cloudflare Pages: Edit")
   and `CLOUDFLARE_ACCOUNT_ID`:
   ```bash
   gh secret set CLOUDFLARE_API_TOKEN -R <owner>/<repo> < token-file
   printf %s <account-id> | gh secret set CLOUDFLARE_ACCOUNT_ID -R <owner>/<repo>
   ```
   Until the token exists the workflow still builds and runs the checks, but skips the deploy.
5. **Mezon:** in <https://mezon.ai/developers/applications> -> the app -> **OAuth2** tab, add the redirect
   `https://<project>.pages.dev/auth/callback` (exact) and keep the `openid` scope enabled.
6. **Push to `main`.** `.github/workflows/cloudflare-pages.yml` builds with `_config.yml,_config.cloudflare.yml`,
   fails if `_site` contains private/student folders (`2026/`, `students/`, `grades/`, `private/`, `functions/`, `tests/`)
   or a file over 25 MiB (Cloudflare Pages limit), runs the login unit tests, then deploys to production.
7. **Check:** `scripts/mezon/verify.sh <project> /contents/` -> `/` is 200, lessons redirect to `/login/`,
   `/auth/login` goes to Mezon with the right `redirect_uri`, and Mezon says the redirect is accepted.

Never put student data (grades, attendance, student codes) in the repo; keep such folders git-ignored. For a manual
deploy use `scripts/mezon/deploy.sh <repo-dir> <project>`: it builds from a clean `git archive` (so git-ignored student
files can never be uploaded), re-checks `_site`, then runs `wrangler pages deploy`.

On Linh's Mac the full rollout scripts (apply the snippet to an existing course, commit, deploy, verify) are in
`~/teaching/_mezon-rollout/`.

## Files

| Path | Purpose |
|---|---|
| `functions/auth/login.js` | `GET /auth/login?return=/path` -> Mezon `/oauth2/auth` (scope `openid`, `state`, PKCE `S256`; state and verifier in a 10-minute encrypted HttpOnly cookie). |
| `functions/auth/callback.js` | Checks `state`, `POST /oauth2/token` (form-urlencoded, `client_secret_post`, `code_verifier`), reads `/userinfo`, sets the session cookie. |
| `functions/auth/me.js`, `logout.js` | Who is logged in / log out. |
| `functions/_middleware.js` + `functions/_lib/config.js` | Page gate. Config: public vs login paths. |
| `functions/_lib/site.js` | `legacyBase`: old GitHub Pages path prefix to redirect (only for a course moved from GitHub Pages; `''` for new ones). |
| `_includes/mezon-login.html`, `public/js/mezon-login.js`, `public/css/mezon-login.css` | Header button / user badge. |
| `login.html` | Public `/login/` page. |
| `_config.cloudflare.yml` | `baseurl: ""`, the pages.dev `url`, `mezon_login.enabled: true`. |
| `_routes.json` | Paths that skip Functions (`/public/*`, `/img/*`). Keep consistent with `publicPaths`. |
| `tests/mezon-auth/auth.test.mjs` | `node --test tests/mezon-auth/auth.test.mjs` |
| `scripts/mezon/` | `secrets.sh`, `deploy.sh`, `verify.sh` helpers (no secrets inside). |

Session: HMAC-signed cookie `mz_session` (HttpOnly, Secure, SameSite=Lax, 7 days; `SESSION_TTL_SECONDS` to change)
with only `user_id`, username, display name and avatar. Email is never stored. Users are keyed on `user_id`, not `mezon_id`.

## Gate rules (`functions/_lib/config.js`)

- Default: every page needs a Mezon login except the home page (and its pagination), `/login/`, `/auth/*`,
  `/public/`, `/img/`, `robots.txt`, sitemaps and common asset files (css, js, images, video).
- `defaultAccess: 'public'` + `loginPaths: [...]` protects only listed prefixes; the longest matching rule wins.
- `gateEnabled: false` keeps login but protects nothing. If the three secrets are missing the gate is off.
- Anonymous page requests -> `302 /login/?return=<path>`; others -> 401. Protected pages are `Cache-Control: private, no-store`.

## Local test

```bash
cp .dev.vars.example .dev.vars   # fill in; git-ignored
bundle exec jekyll build --config _config.yml,_config.cloudflare.yml
npx wrangler pages dev _site --port 8788
node --test tests/mezon-auth/auth.test.mjs
```

## Reuse in another course

Copy `functions/`, `tests/mezon-auth/`, `_routes.json`, `login.html`, `_includes/mezon-login.html`, `public/js/mezon-login.js`,
`public/css/mezon-login.css`, `.dev.vars.example`, `_config.cloudflare.yml`, `.github/workflows/cloudflare-pages.yml`;
add the include to the header, the CSS/JS tags (wrapped in `{% if site.mezon_login.enabled %}`), the `mezon_login:` block and
`exclude: [functions, tests, MEZON_LOGIN.md]` / `include: [_routes.json]` in `_config.yml`; create the Pages project, set the
three secrets, and register `https://<project>.pages.dev/auth/callback` in the Mezon OAuth2 tab.

## Limits

- Sessions are stateless: logout clears the cookie; a copied cookie stays valid until it expires.
- Functions run for every path not excluded in `_routes.json`; static-only traffic is free, Functions requests count toward the Cloudflare quota.
