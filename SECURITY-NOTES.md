# Security notes — taxcalculator.bd (21 Dec 2026)

## What this change does
- Adds `<meta name="referrer" content="strict-origin-when-cross-origin">` and an
  enforcing Content-Security-Policy **meta** tag to the 22 main HTML pages
  (homepage, pricing, confirmation, VAT/TDS suite, PWD/GP calculator, guides
  index + 11 guides, about/contact/privacy/terms/cookies) and to the templates
  in `scripts/generate_hs_pages.py` / `scripts/generate_taxcalc_guides.py`, so
  regenerated pages inherit them.
- Adds `.well-known/security.txt` and `.github/dependabot.yml`.

## Honest limits of the meta CSP
- The calculators, GA config and click handlers are inline, so the policy must
  allow `'unsafe-inline'` for scripts/styles. That means it does **not** stop
  injected inline script (classic XSS). It still blocks loading scripts/objects
  from other origins, `<base>` hijacking, form posts to other origins, and
  data exfiltration via `connect-src`/`img-src` to unlisted origins.
- Meta CSP cannot set `frame-ancestors`, `sandbox` or reporting — clickjacking
  protection needs a real header (below).
- The ~500 generated pages under `hs/<code>/` are not edited individually;
  they pick the metas up only when regenerated. The Cloudflare header below
  covers them (and everything else) immediately.
- `connect-src` allows `https://docs.google.com` for the "public CSV URL"
  feature; arbitrary pasted CSV hosts will now be blocked by the browser.

## The real fix: Cloudflare (pending account access)
taxcalculator.bd is behind Cloudflare, so real headers need no code change.
When Cloudflare access is available, apply:
1. SSL/TLS → Edge Certificates → **Always Use HTTPS: On**.
2. SSL/TLS → Edge Certificates → **HSTS: Enable**, max-age **12 months**,
   **Include subdomains: On**, **Preload: Off** (only enable preload after
   weeks of clean HSTS and a deliberate submission to hstspreload.org).
   Cloudflare then sends `Strict-Transport-Security: max-age=31536000; includeSubDomains`.
3. Rules → Transform Rules → **Modify Response Header** (or a Snippet), apply
   to all requests on taxcalculator.bd, set:
   - `X-Content-Type-Options: nosniff`
   - `Referrer-Policy: strict-origin-when-cross-origin`
   - `X-Frame-Options: SAMEORIGIN`
   - `Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=()`
   - `Content-Security-Policy:` the same policy as the meta tag, plus
     `frame-ancestors 'self';` (header-only directive).
   Start the header CSP as `Content-Security-Policy-Report-Only` for a week,
   check the browser console on the homepage/pricing/chat, then enforce and
   remove the meta tags if desired.

## Baseline (live audit, 21 Dec 2026)
No HSTS or other security headers; TLS 1.0 rejected; `/.env` and `/.git`
return 404. No hardcoded secrets found in the fetched pages/scripts.
