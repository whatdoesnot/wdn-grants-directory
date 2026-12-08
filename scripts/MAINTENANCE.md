# WDN Grants Directory: weekly maintenance

The live directory is a static site served from this GitHub repo by GitHub Pages, on the domain in `CNAME`. It is a single page (`index.html`) with the data inlined. The source of truth for the data is `grants.json` in the repo root. `scripts/build.py` validates the JSON and inlines it into the page. Pushing to `main` redeploys the site within a minute or two.

Do not touch `content/about.md`, `content/events.json`, `content/copy.md`, `accessibility.html`, the footer or any legal wording: the owner manages those. Only change `lastChecked` on entries you actually re-verified.

## Each weekly run

1. Clone the repo and work on `main`. build.py expects `grants.json` and `index.html` in its parent folder, which is the repo root.
2. **Start with the unconfirmed listings.** Entries with status "Check dates" or `checked: false` are shown on the site with an "Unconfirmed" or "Unverified" label. Each week, try to confirm as many as you can: set the right status (Open, Closing soon, Upcoming, Invite only), put the next round's timing in `deadline` and `date`, and set `checked: true` once verified against the funder's own page. Never guess dates to clear the label. In the summary, list how many are still unconfirmed and which ones changed.
3. Then re-check every other entry against current information, using web search and the funder's own pages where you can reach them:
   - Funder websites are on this environment's allowed list, so open each listing's page directly first. Some sites (for example Arts Council England, london.gov.uk and some councils) answer automated requests with 403 or "not found" even when the page exists: for those, use a web search limited to the funder's own site. Never try to get round a site's bot check.
   - If a listing's link really has moved (search shows a new address on the funder's site), update `link` and `source`.
   - When you add a funder whose website isn't reachable, list its address in your summary so the owner can allow it.
   - Is it still running? Is the status right (Open / Closing soon / Upcoming / Check dates / Invite only)?
   - Is the deadline or round right? `date` is the ISO closing date, or null if it's rolling or not yet announced.
   - Are the amount and the eligibility right?
   - Set `lastChecked` to today on every entry you checked. Set `checked: true` once it's confirmed against a reliable source, and update `source` to that URL.
4. When an entry changes in a way an applicant would care about (it opened, closed, has a new deadline, a new amount, or was paused), set `change` to a short plain-English line (under 70 characters) and `changedOn` to today.
5. Add new opportunities only once you've verified them, with every required field filled in (copy the shape of an existing entry). Set `added` to today (this drives the NEW badge and "New this week"). If `amount` is long, also add `amountShort` (up to 28 characters) for the cards. Priorities, in order:
   - money that isn't a grant (loans, match funding, prizes, in-kind, tax reliefs)
   - funds for individuals
   - London borough schemes with a confirmed live call
   - core and capacity funders that accept CICs
6. Never invent or guess dates or amounts. If you can't confirm something, set `status` to "Check dates" and say why in `note`.
7. Remove an entry only if the programme has ended for good. Mention every removal in the summary.
8. Run `python3 scripts/build.py`. It must print `OK`. Fix any validation errors it reports.
9. Commit `grants.json` and `index.html` together with a message like `Weekly re-check YYYY-MM-DD: N changed, N added`, and push to `main`. Then check the live site loads.
10. Write a short summary:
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
- `women`: true when the opportunity is only for women (including ones that also welcome non-binary or gender-diverse people). Shown as a "For women" tag with its own quick pick. The owners want this list to grow: each week, look for new women-only funds, prizes and bursaries, especially in London and the arts.

## First Monday of each month: "Unlock in numbers"

After the weekly re-check, if today is the first Monday of the month:
1. Run `python3 scripts/report.py` (it reports on last month).
2. If it works, commit `reports/YYYY-MM.md` with the message `Unlock in numbers YYYY-MM` and push to `main`, and put the headline figures and the PR line in your summary.
3. If it fails because the GoatCounter API can't be reached or the key is missing, don't retry or work around it: say so in the summary so the owner can add the key or allow `wdncollective.goatcounter.com`.
