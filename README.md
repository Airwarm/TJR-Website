# TJR Plumbing & Tiling website

This is the source for the TJR replacement site, not a live deployment. The current public site and both domains' DNS are unchanged.

## Build the site

- Run `python3 build.py` from the repository root. Site pages are generated in `dist/`; the source copy lives in `build.py` and `content/`. The approved photos, styles and browser scripts live in `dist/assets/`.
- Run `python3 scripts/package-krystal.py TJR-website-apache-php.zip` to create the existing Apache/PHP handoff package. This package includes Apache URL rewriting. The contact page no longer posts to the old PHP handler: it links to the separate TJR-owned Microsoft Forms enquiry form.
- The optional private-preview worker can be built with `python3 scripts/build-worker.py`. Its D1 schema is in `drizzle/`. Its inbox is disabled unless a private runtime variable named `TJR_INBOX_OWNER_EMAIL` is configured. Do not put account credentials, deployment tokens, enquiry data or mail secrets in Git.

## Hosting is a separate decision

No GitHub Pages configuration or automatic publishing workflow is included. The public pages do not need a server-side form handler. Enquiries are collected by the separate TJR Microsoft Form. Confirm a test response is saved and the notification reaches the TJR mailbox before changing the live site. Never include customer responses or private form administration links in Git. Verify the site's existing URLs, HTTPS and a test enquiry before changing website DNS. Preserve `plumbershipley.co.uk` mail settings.

The private review snapshot includes the Airwarm footer link, not the removed quote link under the Leeds gallery photo.
