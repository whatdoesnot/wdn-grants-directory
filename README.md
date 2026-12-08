# What Does Not® Unlock

A free funding directory by What Does Not: grants, loans, prizes and hidden pots of money for artists, collectives, CICs, charities, small companies and individuals.

## How it works
- The directory is `index.html`, styled by `assets/site.css`. The funding data lives in `grants.json` and is copied into the page by `scripts/build.py`.
- `accessibility.html` is a separate static page with the same header and footer. If you change the footer in `index.html`, change it there too.
- Privacy Policy, Terms of Use and Cookie Policy pages are not published yet: they go live once the approved legal text is ready. Their footer links get added at the same time.
- GitHub Pages serves this repo on the domain in `CNAME`. Anything pushed to `main` goes live within a minute or two.
- Every Monday morning a scheduled Claude session re-checks every listing, adds new verified funds, runs `scripts/build.py` and pushes the update. The steps it follows are in `scripts/MAINTENANCE.md`.

## Editing the About page
1. Open `content/about.md` on GitHub and click the pencil icon.
2. Keep the first line as `# Your heading`. Leave a blank line between paragraphs.
3. Click **Commit changes**. The live page updates in a minute or two.

Only people with write access to this repo can change it.

## Changing a listing by hand
Edit `grants.json`, then run `python3 scripts/build.py` (it must print `OK`) and commit both `grants.json` and `index.html`. Field rules are in `scripts/MAINTENANCE.md`.

## Impact form and analytics
- **Share your story button** (About page): set `STORY_URL` near the top of the script in `index.html` to the approved feedback form link. While it's empty, the button opens an email to projects@whatdoesnot.com.
- **Analytics:** GoatCounter (cookieless), dashboard at https://wdncollective.goatcounter.com. Page views include sections and listings as their own pages (`/about`, `/get-ready`, `/saved`, `/grant/<id>`). Actions are logged as events under `event/…`: funder-click, save, eligibility-checked, calendar, report-issue, contact, share-story, instagram, wdn-site, ticket-click, agency-click, partner-enquiry. For the last three, the event's title says where the click came from (nav, next-up, listing, listings, get-ready, about, footer). The snippet is in `<head>` of `index.html` and `accessibility.html`.
- **About page stats** (active opportunities, funding providers, added this month) are worked out from `grants.json` every time the page loads. Nothing is typed in by hand.

## Events, agency and partners

Unlock sends visitors on to the rest of What Does Not®. Every link carries `utm_source=wdn-unlock` and is counted in GoatCounter.

- **What's on:** links in the header, follow band and footer go to the Fatsoma page (https://www.fatsoma.com/p/what-does-not).
- **Next up card:** add events to `content/events.json` to show the next one on the home page. It also shows in listings whose area matches an event tag, and on Get ready if the event is tagged `funding`. Edit the file on GitHub; it goes live without a build. Past events hide themselves. With `[]` nothing shows except the What's on links.

```json
[
  {
    "id": "winter-social",
    "title": "Winter Social",
    "date": "2027-01-20",
    "time": "7pm",
    "venue": "Peckham, London",
    "pitch": "One line on why to come.",
    "link": "https://www.fatsoma.com/e/...",
    "image": "https://... (optional)",
    "tags": ["funding", "Music", "Community"]
  }
]
```

  Tags can be `all` (shows in every listing), `funding`, or any area name used in the directory (Music, Visual Arts, Theatre & Dance, Literature, Screen, Heritage, Community, Youth, Social investment…). `python3 scripts/build.py` checks the file.
- **Agency:** "Work with our agency", "Hire our agency" and the Get ready line go to https://whatdoesnot.agency/.
- **Partners:** the "Partner with What Does Not®" block on About and the footer link go to https://whatdoesnot.com/ (campaign `partner`), with an email option.

## Editing the site's wording

Most marketing text lives in `content/copy.md`: the home page tagline and intro, the Instagram box, Get ready's intro and agency line, and the About page's impact and partnership boxes. On GitHub, open the file, click the pencil, change the text under a `## ...` heading, and commit. The site updates in a minute or two, with no build needed. Instructions are at the top of the file. About's main text stays in `content/about.md`.

To make another piece of text editable, add `data-copy="some.key"` to its element in `index.html` (add `data-block` too if it should allow several paragraphs) and a matching `## some.key` section to `copy.md`.

## Saved lists and share links

Saved lists live in the visitor's own browser (no accounts). In Saved, "Share or move my list" copies a link like `https://www.wdncollective.com/#saved=fund-a,fund-b`. Opening it on another device adds those listings to that browser's Saved list. The link holds only listing ids, nothing personal.

The disclaimers in the footer, About and each listing are in `content/copy.md` (`disclaimer.full`, `disclaimer.short`).

## Branded sharing

The listing "Share" button and Saved's "Share or move my list" open the phone's share sheet (or copy on desktop). Shared text links back to the listing on Unlock with `?s=share` and ends with the sign-off in `content/copy.md` (`share.signoff`). Copy summary and calendar files carry the sign-off too. Visitors arriving from a shared link see a dismissible welcome strip with a Follow @whatdoesnot button (`share.welcome`). GoatCounter events: share-listing, share-saved; arrivals show as `?s=share` visits, and follows from the strip are instagram events titled shared-welcome.

## Usage data for PR

Everything is counted anonymously in GoatCounter (https://wdncollective.goatcounter.com): no cookies, no accounts, no personal data.

**Tag every link you post** so each promotion shows up separately under Campaigns or Referrers: add `?ref=` and a short name.
- Instagram bio: `https://www.wdncollective.com/?ref=ig-bio`
- A post or story: `?ref=ig-post-jan`
- Newsletter: `?ref=newsletter-jan`
- A partner or press piece: `?ref=partner-name` / `?ref=press-name`

**What's counted** (events appear as `event/...`):
| Event | Use it for |
|---|---|
| funder-click, funder-area/…, funder-reach/london, funder-value/… | "People clicked through to funders X times, Y% London funds" |
| eligibility-checked, profile/…, profile-where/…, profile-focus/…, profile-need/… | "4 in 10 users are individual artists" (only from answers people choose to give) |
| pulse/yes, pulse/notyet, pulse/no | "8 in 10 people found something to apply for": a one-tap question shown once, on a later visit after someone clicks through to a funder |
| search/… | What people look for (and what's missing) |
| quick/…, filter/… | Which quick picks and filters get used |
| save, share-listing, share-saved, calendar | Engagement |
| instagram, ticket-click, agency-click, partner-enquiry | Traffic sent to the rest of What Does Not® |

**Monthly report:** `python3 scripts/report.py 2027-01` writes `reports/2027-01.md`, an "Unlock in numbers" summary with headline figures and a ready-to-use PR line. It needs a read-only GoatCounter API key (GoatCounter → Settings → API → "Read statistics"), saved as a network secret for `wdncollective.goatcounter.com` in the cloud environment. Click-throughs are visits to funders, not applications or awards, so word PR claims accordingly.
