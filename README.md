# understandaiwithme-site

Static site for UnderstandAIwithMe: the problem grid, matched fix pages, guides, disclosure and privacy pages.

## How it works

- `site.json` holds the site settings and the 10 grid tiles (label, matched page copy, offer).
- `guides/*.md` are the written guides. Each has front matter with `title`, `description`, `date` and `tile` (the grid tile it points to).
- `assets/style.css` is the stylesheet.
- `python3 build.py` regenerates everything into `public/`, including `sitemap.xml` and `robots.txt`.
- Cloudflare Pages serves `public/` directly (no build command needed). Every push to `main` goes live.

## Switching an offer on

When a partner approves, change that tile in `site.json`:

```json
"offer_type": "live",
"offer_url": "https://the-tracking-link"
```

Then run `python3 build.py` and push. Tiles marked `pending` send visitors to the email list until then.

## £1 prompt packs (/packs/)

Own product (15 Dec 2026): "10 AI Prompts for <trade>" one-page PDFs, £1 each, sold through Systeme.io order forms. Settings live in `site.json` under `packs`. A `/packs/<slug>/` page, the `/packs/` list and the small card on the guides named in each item's `guides` are built only when that item's `checkout_url` is set; with every URL empty the build output is unchanged. The PDFs themselves are paid files and are never committed here (source: products/trade-packs/ in the project folder).

## Tracked partner links (/go/)

Every partner link on the site points to `/go/<slug>` instead of the raw affiliate URL. `functions/go/[offer].js` counts the click and redirects to the real link from `site.json` → `go_links` (copied into `lib/go-links.js` by `build.py`).

- Own products (15 Dec 2026): `/go/pack-plumbers`, `/go/pack-electricians`, `/go/pack-builders`, `/go/packs` and `/go/kit` redirect to our own /packs/ and /kit/ pages, so posts can link them with `?src=<channel>` and the Monday check counts product clicks by channel like partner clicks. The pages themselves link straight to the Systeme.io checkout.
- To add an offer: add `"slug": "https://the-tracking-link"` to `go_links`, then give the tile or recommended item `"go": "slug"`. Run `python3 build.py` and push.
- Counting needs a KV namespace bound to the Pages project as `CLICKS` (one-time setup in Cloudflare). Without it, links still redirect but aren't counted.
- **Channel tags (7 Dec 2026):** every /go/ link carries `?src=<channel>` so the count shows where the click came from. `build.py` adds `src=guide` (guides, money pages, countdown), `src=site` (tiles, recommended tools, build page) and `src=checklist` automatically, so in markdown keep writing plain `[text](/go/slug)`. Links we post elsewhere are tagged by hand: `youtube` (long-video description or pinned comment), `short` (YouTube Shorts description), `facebook`, `linkedin`, `email` (Admin Fix emails, newsletters), `outreach` (guest posts, partner emails). TikTok captions carry no URLs. Untagged clicks are classified from the Referer (youtube.com, facebook.com, linkedin.com, tiktok.com, webmail, else `external`; none = `untagged`).
- **Test clicks:** `?src=test` and any browser marked once by opening `/go/_test-on` (cookie on /go/ only; `/go/_test-off` removes it) are stored with channel `test`. Reports leave them out.
- **Bot clicks (14 Dec 2026):** automated clicks are stored with channel `bot` and the reason in the last key part, e.g. `2026-12-14|caroola|bot|own-no-ref`. Reasons: `ua` (crawler or preview bot user agent: Googlebot, bingbot, facebookexternalhit, Twitterbot, LinkedInBot, ...), `script` (curl, python, node, HeadlessChrome, Playwright, link checkers, SEO tools, or no user agent), `no-lang` (no Accept-Language header), `no-referer` (no Referer and no `?src=`), `own-no-ref` (`src=guide`/`src=site` without a Referer from our own site; real clicks on our pages always send one). Bots still get redirected. Reports leave `bot` out of the real count and show it on its own line.
- Counts are stored as `date|slug|channel|page` → number (page = our page path, the referring host, or `-`). Keys from before 7 Dec 2026 have three parts (`date|slug|page`) and count as `untagged`. No IP addresses or personal data.
- impact.com links (`*.sjv.io`) also get `subId1=<channel>` (on our own pages `<channel>-<page>`), so impact.com commission reports show where it earned.
- `/go/` is blocked in robots.txt and the links carry `rel="sponsored nofollow"`.
- In a guide or money page, write partner links as `[text](/go/slug)`. `build.py` adds `?src=guide` and `rel="sponsored nofollow noopener"` and stops with an error if the slug isn't in `go_links`. `/go/` links are redirects, not built pages, so a link check should treat any slug listed in `go_links` as valid.

## Rules for content

- One useful guide beats five thin ones. Every guide must contain real steps from a video, live or genuine experience.
- Every guide points to exactly one tile.
- Every affiliate link keeps `rel="sponsored"` and the disclosure line.
- Never promote finance offers on TikTok; on the site, keep the "not financial advisers" note.

## Self Assessment countdown (/self-assessment-countdown/)

`countdown/self-assessment-countdown.md` holds the page copy. The weeks-left line is worked out by `build.py` and again live in the browser. Every Monday until 31 January 2027 the Daily website article run rewrites only the first `##` section ("This week: ...") plus `week_of` and `updated` in the front matter, using the week-by-week plan further down the page. `- [ ] ` list items become tick boxes. One `/go/caroola` link only. After 31 January the page switches to "The deadline has passed"; the content then needs a rewrite (next deadline 31 January 2028) or a redirect.

## Own product: the Self Assessment Kit (14 Dec 2026)

`site.json` → `kit` controls our own £7 spreadsheet kit. While `kit.checkout_url` is empty nothing is built or shown. Paste the Systeme.io order-form URL there and run `python3 build.py`: that builds `/kit/self-assessment/` (sales page, in the sitemap) and adds a small kit card above the email card on the guides listed in `kit.guides` and on the countdown page. The product file itself lives in the project folder (`products/sa-kit/`), not in this repo.

## Quote follow-up writer (/tools/quote-follow-up/, 19 Dec 2026)

Free tool for UK tradespeople: type the job and price (or paste the quote to pick out the total), pick a tone and text/email, and get three ready-to-send messages: with the quote, day 3, and day 7 (day 10 for a big job). Built by `build_quote_tool()` in `build.py`; the wording lives in `assets/quote-follow-up.js`.

- No AI call, no API key, no sign-up: tried wording is filled in inside the browser, so it is free to run and nothing typed leaves the page. "Another wording" swaps between two versions per tone.
- Extras: Copy, Open in WhatsApp / Open in email (subject filled in), and a calendar file with the day 3 and last-note reminders (made in the browser).
- Next step on the result: `/go/setup?src=tool` (Trade Admin Setup) plus the free FIX email. Clicks show under channel `tool`.
- Use count: the first press of "Write my messages" per page load sends `{"tool":"quote-follow-up"}` to `functions/api/tool-use.js`, which adds 1 to `date|tool-quote-follow-up|use|-` in the CLICKS KV (bots and scripts go to `...|bot|-`). Nothing typed is sent. The Monday check reads these keys with the /go/ clicks.
- Linked from: /tools/, the home page tools section, the footer, every guide's footer line, the quote follow-up guide and /setup/.

## Free fix page and cards (/free-fix/, 20 Dec 2026)

The free fix (email your after-quote text to hello@ with FIX in the subject, rewritten within a working day) is the lead offer for the Trade Admin Setup. `build_free_fix()` builds `/free-fix/` (a short URL to say in videos and posts: link it as `/free-fix/?src=<channel>`), and `fix_card()` puts the same offer on every guide, the countdown page and /setup/. The "Email us your text" button opens the visitor's email with the subject and questions already filled in; "Copy our email address" is the fallback for in-app browsers that can't open a mail app. `assets/free-fix.js` counts one button press per page load in KV as `date|tool-free-fix|use|<src>` (src = the page's `?src=` channel, else where the button sits: guide, countdown, setup, page). Nothing typed is read or sent.

## Write It For Me (/setup/write-it-for-me/, 23 Dec 2026)

Optional monthly plan for Trade Admin Setup buyers. `site.json` → `monthly` holds the price and the Systeme.io order-form URL. While `monthly.checkout_url` is empty, the page and the "Is there a monthly fee?" answer on `/setup/` are not built. The page also holds the terms and how to cancel, so keep it live for as long as anyone is subscribed. `/go/write?src=<channel>` is the link we send.
