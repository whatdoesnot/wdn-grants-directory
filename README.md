# WDN Grants Directory

A free funding directory by What Does Not: grants, loans, prizes and hidden pots of money for artists, collectives, CICs, charities, small companies and individuals.

## How it works
- The whole site is `index.html`. The funding data lives in `grants.json` and is copied into the page by `scripts/build.py`.
- GitHub Pages serves this repo on the domain in `CNAME`. Anything pushed to `main` goes live within a minute or two.
- Every Monday morning a scheduled Claude session re-checks every listing, adds new verified funds, runs `scripts/build.py` and pushes the update. The steps it follows are in `scripts/MAINTENANCE.md`.

## Editing the About page
1. Open `content/about.md` on GitHub and click the pencil icon.
2. Keep the first line as `# Your heading`. Leave a blank line between paragraphs.
3. Click **Commit changes**. The live page updates in a minute or two.

Only people with write access to this repo can change it.

## Changing a listing by hand
Edit `grants.json`, then run `python3 scripts/build.py` (it must print `OK`) and commit both `grants.json` and `index.html`. Field rules are in `scripts/MAINTENANCE.md`.
