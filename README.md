# TJR Plumbing & Tiling website

This is the source for the TJR replacement site, not a live deployment. The current public site and both domains' DNS are unchanged.

## Build the site

- Run `python3 build.py` from the repository root. Site pages are generated in `dist/`; the source copy lives in `build.py` and `content/`. The approved photos, styles and browser scripts live in `dist/assets/`.
- Run `python3 scripts/package-krystal.py TJR-website-apache-php.zip` to create the existing Apache/PHP handoff package. This package expects Apache URL rewriting and a working PHP mail setup. The contact form's delivery to the TJR inbox must be checked on the intended host before launch.
- The optional private-preview worker can be built with `python3 scripts/build-worker.py`. Its D1 schema is in `drizzle/`. Its inbox is disabled unless a private runtime variable named `TJR_INBOX_OWNER_EMAIL` is configured. Do not put account credentials, deployment tokens, enquiry data or mail secrets in Git.

## Hosting is a separate decision

No GitHub Pages configuration or automatic publishing workflow is included. GitHub Pages cannot run the PHP handler; do not publish this build there with the current form. An independently tested, TJR-only form endpoint would be needed first for a static host. Do not reuse Airwarm's endpoint or inbox. Verify the site's existing URLs, HTTPS and a test enquiry before changing website DNS. Preserve `plumbershipley.co.uk` mail settings.

The private review snapshot includes the Airwarm footer link, not the removed quote link under the Leeds gallery photo.
