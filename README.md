# Gitup — GitHub Onboarding Journey

A friendly, bilingual guide for helping individuals and small businesses create a public GitHub presence. It walks visitors through a five-step onboarding journey and helps them draft a GitHub profile README plus a personal CV or company profile.

## What it does

- Provides an English and Traditional Chinese interface.
- Offers separate flows for a personal profile/CV and an SME company profile.
- Guides users through account creation, username selection, drafting, review, and publication.
- Generates Markdown previews for `README.md` and `CV.md` or `COMPANY.md`.
- Lets visitors copy or download the generated Markdown.
- Adapts to mobile screens and the visitor's light/dark system preference.
- Includes reminders to keep passwords, verification codes, identity details, and other private information out of public profiles.

## Run locally

No build tools, backend, or API credentials are required. Open `index.html` in a modern browser, or serve the project directory with any static web server.

Run the local smoke tests with:

```sh
python3 scripts/test_site.py
```

The test checks required page controls, duplicate HTML IDs, safe new-tab links, and inline JavaScript syntax (Node.js is required for the syntax check).

## Automated testing and deployment

The workflow in `.github/workflows/pages.yml` runs smoke tests on pushes and pull requests targeting `main`. After tests pass, pushes to `main` deploy the standalone site to GitHub Pages. A deployment can also be started manually from the Actions tab using **Test and deploy Gitup → Run workflow** on `main`.

Only `index.html` is included in the Pages artifact; the README, license, and test files are not deployed. The expected site address is [https://aimproasia20-ui.github.io/Gitup/](https://aimproasia20-ui.github.io/Gitup/). GitHub Pages must be available for this repository and may require account-plan or repository settings support.

## Privacy and external services

Profile text is assembled in the visitor's browser; this page does not submit or save the form fields. Visitors should only publish information they are comfortable making public. The page links to GitHub and provides optional email and WhatsApp contact links. Google Fonts are loaded from Google when available. Those third-party services are subject to their own policies.

The repository is private, but the GitHub Pages website is intended to be publicly accessible. The page currently displays a WhatsApp number and email address; review the page content before changing it or sharing its public URL.

## Files

- `index.html` — complete standalone onboarding website.
- `scripts/test_site.py` — local smoke-test script used by CI.
- `.github/workflows/pages.yml` — automated test and Pages deployment workflow.
- `README.md` — this project guide.
- `LICENSE` — proprietary / All Rights Reserved notice; no general reuse license is granted.

## License

All rights reserved. See [`LICENSE`](LICENSE). No permission to copy, modify, redistribute, sublicense, or create derivative works is granted by default.
