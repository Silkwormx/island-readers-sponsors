# Island Readers Sponsors

Standalone sponsor website for [Island Readers](https://islandreadersapp.com/), created by Justine Peters, a special education reading teacher in Okinawa. Island Readers is a paid Science of Reading phonics program. Sponsors can purchase it for a school, district, classroom, or group of readers, and individuals can purchase it themselves.

This is a **draft**. It is kept local for review and has not been published.

## What's on the page
- Hero: sponsor Island Readers for a school, district, classroom, or group of readers, or purchase it, with a 30-second commercial showcase frame
- Two Ways In: Sponsor a school or district, and Purchase Island Readers. Both use the existing inquiry email.
- What Island Readers Does: real screens from the live app (Stop 1 Today's Mission, Island Blending Board, Decodable Stories, Island Trail, Student and Teacher Mode)
- What Being a Sponsor Looks Like: three tabbed mockups (commercial end card, Proud Sponsor badge, custom song commercial)
- Sponsor Options: Monthly / One-Time toggle, three tiers, and a Community and Custom Sponsors note. Prices are draft suggestions.
- Sponsor or Purchase: inquiry form that opens a prefilled email and shows a copyable summary. No backend, nothing stored.

## Files
- `index.html`, `styles.css`, `app.js`
- `assets/`: fonts (Andika, SIL Open Font License), brand art, app screenshots, `video/` folder for the commercial
- `previews/`: review screenshots (not needed for the live site)
- `work/`: helper scripts used to build and check the site

## Before launch
1. Set the sponsor email: in `app.js`, change `SPONSOR_EMAIL` (currently `sponsor-placeholder@example.com`).
2. Add the commercial: drop `island_readers_30s_framework.mp4` or `island_readers_30s_commercial.mp4` into `assets/video/`. Until then the page shows the preview poster.
3. Review or edit the draft tier prices in `index.html`.
4. Optional: wire the form to Formspree or Google Forms instead of email.

## Publishing (only after Justine approves)
Planned repository: `Silkwormx/island-readers-sponsors` on GitHub Pages.
1. Push this folder to the repository on the `main` branch.
2. In the repository settings, open Pages and choose "Deploy from a branch", branch `main`, folder `/ (root)`.
3. The site will appear at `https://silkwormx.github.io/island-readers-sponsors/`.

## Run locally
```
python3 -m http.server 8771
```
Then open http://localhost:8771/
