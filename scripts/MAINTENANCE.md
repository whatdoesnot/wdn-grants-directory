# WDN Grants Directory: weekly maintenance

The live directory is a static site served from this GitHub repo by GitHub Pages, on the domain in `CNAME`. It is a single page (`index.html`) with the data inlined. The source of truth for the data is `grants.json` in the repo root. `scripts/build.py` validates the JSON and inlines it into the page. Pushing to `main` redeploys the site within a minute or two.

Do not touch `content/about.md`, `content/events.json`, `content/copy.md`, `accessibility.html`, the footer or any legal wording: the owner manages those. Only change `lastChecked` on entries you actually re-verified.

## Each weekly run

1. Clone the repo and work on `main`. build.py expects `grants.json` and `index.html` in its parent folder, which is the repo root.
2. Re-check every entry against current information, using web search and the funder's own pages where you can reach them:
   - Is it still running? Is the status right (Open / Closing soon / Upcoming / Check dates / Invite only)?
   - Is the deadline or round right? `date` is the ISO closing date, or null if it's rolling or not yet announced.
   - Are the amount and the eligibility right?
   - Set `lastChecked` to today on every entry you checked. Set `checked: true` once it's confirmed against a reliable source, and update `source` to that URL.
3. When an entry changes in a way an applicant would care about (it opened, closed, has a new deadline, a new amount, or was paused), set `change` to a short plain-English line (under 70 characters) and `changedOn` to today.
4. Add new opportunities only once you've verified them, with every required field filled in (copy the shape of an existing entry). Set `added` to today. Priorities, in order:
   - money that isn't a grant (loans, match funding, prizes, in-kind, tax reliefs)
   - funds for individuals
   - London borough schemes with a confirmed live call
   - core and capacity funders that accept CICs
5. Never invent or guess dates or amounts. If you can't confirm something, set `status` to "Check dates" and say why in `note`.
6. Remove an entry only if the programme has ended for good. Mention every removal in the summary.
7. Run `python3 scripts/build.py`. It must print `OK`. Fix any validation errors it reports.
8. Commit `grants.json` and `index.html` together with a message like `Weekly re-check YYYY-MM-DD: N changed, N added`, and push to `main`. Then check the live site loads.
9. Write a short summary:
   - counts of entries checked, changed, added and removed
   - deadlines in the next 30 days
   - anything you couldn't verify

## Field reference

Required on every entry: title, funder, amount, deadline, status, kind, fundingType, elig, structures, reach, area, cat, desc, how, link (https), checked, effort (1–3), lastChecked, source.

| Field | Values |
|---|---|
| `structures` | charity, cio, cic_guarantee, cic_shares, ltd_nonprofit, ltd, sole_trader, individual, unincorporated |
| `reach` | UK, England, London, Borough, Other nations. Borough entries list the boroughs in `boroughs`. |
| `kind` | grant, programme, support, hub |
| `fundingType` | grant, loan, prize, match, inkind, tax, programme, support, directory |

Optional fields:
- `condition`: shown as "Check first", e.g. "your council has a current open call"
- `incomeMax`: number
- `needs`: list of project, core, development, startup, capital, travel, hardship, marketing
- `decisionWeeks`: number
- `matchRequired`: boolean
- `effortWhy`: text
- `openTrusting`: true only if confirmed on IVAR's Open and Trusting list, otherwise null
- `note`: text
- `added`, `change`, `changedOn`: as described above
- `gem`: true for small or little-known pots you won't find in most directories (shown as "Hidden gem", with its own quick pick). Keep adding these: livery companies, borough Giving schemes, Neighbourhood CIL, artform benevolent funds and travel bursaries.
