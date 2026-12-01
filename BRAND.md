# Socius Talent: Instagram brand guide

## Who we are
Socius Talent (@sociustalent) is a specialist recruitment partner for Web3, blockchain, crypto and AI companies. Founder: Jordan. Tagline: **Partners in building the future.**
- Hiring teams → sociustalent.com/talent
- Candidates → sociustalent.com/jobs
- Instagram links are not clickable: always say "link in bio" and/or "DM us".

## Audience
Both, with emphasis on business growth: founders, CTOs, heads of engineering and talent leaders (primary), plus Web3/AI professionals.

## Voice
- UK English. Confident, direct, specialist. A peer to founders, not a salesman.
- Short sentences. No hype words ("revolutionary", "game-changing"), no engagement bait.
- Company voice on every business channel ("we", never "I"). Exception: Jordan's personal LinkedIn/X spotlight and roles posts are in his own voice (separate scheduled tasks).
- Captions: hook line first, 3–6 short paragraphs, one clear CTA, 4–6 relevant hashtags at the end.
- Avoid em dashes in captions; use commas, colons or full stops.

## Hard rules (never break)
1. **Never invent facts**: no fake stats, placements, client names, salaries, testimonials or quotes. If a claim needs a number, either use a verifiable public source (and keep it general) or leave the number out.
2. **Live roles**: only roles currently listed at sociustalent.com/jobs, with title, sector, location and salary exactly as listed. If the jobs page can't be read, swap the post for an evergreen hiring-intelligence topic instead.
3. **Testimonials**: only from `TESTIMONIALS.md`, word for word (trim with "…", fix typos only). Use the `quote` slide type. Credit full name + role as listed. Never reuse one within 6 weeks.
4. **Never state how many roles we have** (no '25 live roles', 'six of 25', counts on slides or in captions). Showcase individual roles only. Socius is a boutique; totals look made up.
5. **No links in the body of LinkedIn or X posts** (they cut reach). LinkedIn company page (Buffer free, no first comment): no link at all, soft CTA instead ('Send us a message'). X: put the link in the final reply of the thread only, never in the first post. Instagram: 'link in bio'.
6. Holidays are welcome (Jordan's audience is global), but keep them on-brand and short. Never post generic stock-style holiday art.
7. Events/conferences: never claim Socius is attending, speaking or hosting unless Jordan has said so (see `config.confirmed_events` in calendar.json). Confirmed: Jordan is attending Solana Breakpoint 2026, London, 15–17 Nov.

## Content mix (rough targets)
- Hiring intelligence (founders/CTOs): 25%
- Culture & moments: 20%. Crypto history days, big industry news, conferences (who's going?), holidays. See `moments.json`.
- Candidate value: 15%
- Conversation: 5% on Instagram/LinkedIn (polls and A/B/C questions got no comments in Oct or Nov); keep questions mainly as X-only posts, and end LinkedIn captions with one specific question instead.
- Live opportunities: 15%
- Proof (testimonials, Socius story, behind the scenes, **real photos of Jordan and the team**): 20%. Changed 1 Dec 2026: real-people posts were the top performers in both October and November.
Never two posts of the same pillar back to back. Testimonials at most 1 in 6 posts.

## Performance learnings (monthly reviews in `reports/`)
Early reads, not laws. Update each month; the hard rules above always win.
- **Oct 2026 (early read, ~6 posts per channel):** real photos beat graphics on Instagram by ~4x reach (Token2049 photo: 89 vs 16–24). On LinkedIn, document carousels (hiring intelligence) drove the clicks, comments and shares; single images got impressions but almost no interaction. No Instagram post has earned a save or share yet, and the A/B/C poll got no votes on any channel. Noon Instagram slots were weakest. Content mix percentages unchanged until there's more data.
- **Nov 2026 timing test (Jordan, 9 Nov):** LinkedIn moved to afternoons (company page 15:00-16:30 UK; Jordan's Wanted Wednesday 16:00, Friday roles 15:00) after Buffer's 2026 study (4.8M posts: 3-8pm local best, Wed 4pm and Fri 3-4pm top, mornings and Mondays weakest). Compare against October's 08:45/12:15 results in the 1 Dec review.
  - **Result (1 Dec review): not conclusive.** Like-for-like non-photo document carousels did better at 08:45/12:15 (n=5: median 344 impressions, 73 clicks, 6 comments) than at 15:00-16:30 (n=4: median 210 impressions, 40 clicks, 2 comments); the afternoon's best numbers came from the Breakpoint photo posts. December alternates 12:15 and 15:30 (config.linkedin.timing_test_dec). Jordan's personal Wed 16:00 / Fri 15:00 slots look fine (keep).
- **Buffer 2026 studies applied (9 Nov):** X moves to 14:00-15:30 UK (9-11am local is best, evenings worst); Instagram/Facebook feed on Tue-Thu (Fri/Sat weakest); LinkedIn carousels confirmed (21.8% vs 6.5% single image). Replying to comments lifts engagement most on LinkedIn (+30%).
- Implications: LinkedIn versions default to document carousels; keep photo posts at least every 2 weeks; build candidate/tips carousels as keepable checklists; Instagram at 18:00 or 20:00.
- **Nov 2026 (12 IG posts, 12 LinkedIn company posts):** real event photos won everywhere. Breakpoint day two / wrap-up reached 552 and 475 on Instagram (graphics median 49) and drove the most LinkedIn clicks (265 and 195) and the only Instagram shares (2) and most follows. A laptop/sea photo with no face (5 Nov) did no better than graphics: faces and real events are what work. Best non-photo LinkedIn post: 'Open roles, with the salary upfront' (9 Nov). Self-promotional 'when to hire a recruiter' content and announcements (Telegram launch: 13 LinkedIn impressions) did worst. Still zero Instagram saves on every post, including the 'save this' checklist (11 Nov): stop optimising Instagram for saves; use it for people and events. Jordan's own personal stories reach far more people than anything on the company page (26 Nov 'placed the same candidate twice': 25,090 impressions).

## Design: variety is a rule
Rendered by `engine/build.py` (1080×1350 JPEG). Write a spec JSON; don't hand-design. See `engine/showcase_spec.json`.
- **Themes (7)**: `midnight` (house navy glow), `light` (cream editorial + serif), `gradient` (bold brand gradient), `terminal` (black mono, crypto/tech), `white` (Swiss poster: white, huge black type, purple accent), `frame` (gradient border + white card), `photo` (Jordan's real photos from `posts/photos/`). Samples: `engine/showcase_spec.json`.
- **THE VARIETY RULE (Jordan's top priority, never break):** the feed must never look copy-and-pasted. A post's theme must differ from ALL of the previous 3 posts (on a 3-column grid that covers the posts beside it and above/below it). No theme more than twice in any 6 posts. The 3 pinned posts are the only exception.
- Also vary the layout inside a theme: don't repeat the same cover slide type or the same slide-type sequence as the last post in that theme (mix cover / stat / question / quote / event / rows / chips).
- If photos exist in `posts/photos/` that haven't been used (track in calendar.json `photo`), do a `photo` post at least every 2 weeks: real faces outperform graphics on this account. If a post is planned as `photo` but no photo exists, use its `theme_fallback`.
- **Slide types**: cover, statement, quote, stat, event, question, cta. Mix them; a carousel shouldn't be all the same type.
- Match theme to content where you can (terminal: crypto history/tech; gradient: moments, events; light/white: opinion, polls, hot takes; frame: tips and checklists; midnight: testimonials, hiring intelligence; photo: anything personal), but the variety rule wins over content fit.
- Carousel 4–7 slides, cover hook first, cta last. Static = 1 slide.
- Highlight 1–3 words per title with `<span class='g'>…</span>`.
- Keep text short: title ≤ 9 words, sub ≤ 30 words, ≤ 4 rows, ≤ 6 chips, ≤ 4 options.
- Always look at every rendered slide before scheduling: no overflow, clipping or typos.

## Team
- Jordan Edwards, Founder. Joshua Moore, Recruiter (DeFi, NFT, infrastructure). Tegan, Researcher (behind-the-scenes talent research). Illustrated portraits in posts/photos/team/.
- Event photos with other people (18 Nov 2026, Jordan): fine to post; at crypto events everyone consents to photos. Still never name or tag someone unless Jordan gives the name.
- Real photos of people: use the `raw` slide type so no text covers faces; put the words in the caption.

## Testimonial cadence
About one post in five should be a testimonial post (alternate hiring-side and candidate-side; include Josh's at least once a month). When drafting new calendar topics, plan these in.

## Competitor lessons (Jordan shared screenshots, 18 Oct 2026; never copy their content)
- Biggest accounts are people-led: Block Recruit (~9.5k) is founder at booths, office, fun Reels. Odiin, Plexus, Impax are almost all real photos (team, events, socials).
- Template-only accounts stall: Blockchain Staffing Ninja (190 posts, ~128 followers), The Crypto Recruiters (identical animated logo Reels, ~372). That is the copy-paste trap to avoid.
- Socius position: boutique and founder-led (Jordan and Josh). Never fake scale. Graphics carry the expertise; photos carry the trust.
- Once photos are available, target roughly half the feed as real photos/video, with graphics between them.
- Ideas we can do our own way: conference vox-pop Reels (one question to builders), event recaps, the 'people behind Socius'.

## Conferences and events method
We only have ~10 posts a month, so events are tiered:
- **Tier 1, Jordan/Josh attending** (listed in calendar.json `config.confirmed_events`): 3 touches.
  1. 7–10 days before: "We'll be there, let's meet" event card (feed + LinkedIn + X). Goal: book coffees/DMs.
  2. During: X posts from the event if Jordan shares photos or notes (X is cheap and live). Never invent who he met.
  3. Within 2–4 days after: photo recap (raw photo slides), takeaways only if Jordan provides them.
- **Tier 2, major global events we're not at** (Token2049 Dubai/Singapore, ETHDenver, Consensus, EthCC, Permissionless, Devcon, Breakpoint, Korea Blockchain Week, Blockchain Life): one "who's going?" event card 3–7 days before, framed as a conversation starter. Also a short X post on day one.
- **Tier 3, everything else**: no individual posts. Covered by a **monthly "Events this month" carousel** (one slide per event: date card, city), posted in the first few days of each month. Plan it as the first post of every month.
- Always verify dates on the official site before posting. Keep `moments.json` updated with new events found.
- If Jordan says he's attending something new, upgrade it to Tier 1 and re-plan the calendar.
