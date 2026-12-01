# OTLO Trend Desk: extra, opportunistic Reels (Saumya, 30 Nov 2026)

Two scheduled runs a day (morning 07:35 IST, evening 16:05 IST) look for one timely topic and, if it passes every gate,
build and publish ONE extra Reel. These posts are **in addition to** the calendar. They never replace, delay, move or
edit a calendar post, a ready file, or the PREP/PUBLISH/CATCH-UP runs.

## 1. Read first (every run)
- `otlo/insights.md` (what has worked, what to fix; newest notes win), `otlo/RUNBOOK.md` (brand banner, §7 caption v4,
  hard rules), `otlo/toolkit/BRAND.md`, `otlo/handles.md`, today's `otlo/logs/<date>.md`, and the list of
  `otlo/ready/*news*.json` + `*trend*.json` from the last 7 days (no repeat topics unless there is a real new development).
- Instagram connection: `vidiq_social_account_list` (INSTAGRAM). If canPublish is false, build nothing, and reply
  "OTLO ACTION NEEDED: reconnect Instagram in vidIQ".

## 2. Scan (30–40 min max)
Search the web for the last 24–36 hours: Gujarat news (Ahmedabad, Surat, Vadodara, Rajkot, Kutch, Saurashtra), Gujarati
cinema/OTT/music/comedy, Gujarati creators and celebrities, Indian internet trends and viral discussions, food, festivals,
weather moments, cricket and sport with a Gujarat angle, policy changes that touch daily life in Gujarat, NRI-Gujarati news.
Use several queries; prefer DeshGujarat, Gujarat Samachar, Divya Bhaskar, Sandesh, TOI Ahmedabad, Indian Express
Ahmedabad, The Hindu, PTI/IANS/ANI, official handles/press releases, PIB, court and police statements.
Shortlist up to 5 candidates with: what happened, when, why Gujaratis care, sources.

## 3. Virality and engagement assessment (write it into the trend file)
Score each candidate 1–5 on: **relevance** to Gujarati audiences · **freshness** (≤36 h, or still rising) · **audience
interest** (how many people are already talking about it) · **shareability** (would someone send it to the family
group?) · **emotional impact** (pride, nostalgia, surprise, humour, concern) · **relatability** · **hook strength** (can
the first 2 seconds stop a scroll?) · **discussion potential** (a real question people want to answer).
- Pick the best. **Build only if total ≥ 28/40 and no score below 2.**
- **Hard gates (any fail = skip this candidate):** every factual claim on ≥2 independent credible sources; no
  unverified rumours, leaked/private material, doctored or unsourced clips; nothing that targets a private individual;
  no hate, communal or caste angle, no glorifying violence; no medical/financial advice; no topic involving minors as
  subjects of allegations; nothing already covered in the last 7 days without a genuine new development.
- **Allegations, crime, courts, politics:** neutral news format only (reference `otlo/work/2026-11-30-news-lavari-show-fir`):
  attribute every claim ("police said", "as reported"), "alleged" throughout, no verdict, no mocking, include the
  other side or "has not responded", do not tag the accused, ask for respectful comments. Politics: issues and facts
  that affect people, never party promotion or attacks.
- Prefer topics that create conversation, shares and saves over pure outrage. Controversy is a reason to be careful,
  not a reason to post.
- If nothing passes: post nothing. Log the shortlist and scores, and that is a successful run.

## 4. Build (OTLO standard, no shortcuts)
- New dir `otlo/work/<date>-trend-<slug>`, script.json with `"single_take": true`, `"score": "otlo"` and the brand kit.
  25–35 s. First frame readable without sound: the hook is on screen at t=0.
- Hook patterns that worked here (see insights.md): a surprising number, "what we know" news framing, named films,
  places and people people already recognise, a question the viewer wants answered.
- Visuals: official posters, logos and photos first (Commons, official press kits, credited); cutouts, masks, maps,
  timelines, count-ups, kinetic type, dissolves. AI images only if nothing real exists, and labelled as AI.
- Voice: Gujarati (Sulafat, single take). Tone fits the topic: warm for culture, measured for news.
- End card: the OTLO badge + `📖 પૂરી વાત કેપ્શનમાં · Full story in the caption`.
- Caption: v4 structure (RUNBOOK §7), ≤ 2,200 chars. **Language by topic and audience**: Gujarati-first or natural
  Gujarati-English mix where it reads more naturally; English section headings are fine. Sources and credits one per
  line, [keywords] (English + Gujarati), exactly 5 hashtags (last #Otlo), a CTA that fits (comment question, send to
  someone, save). Tags only from `otlo/handles.md` or verified with `vidiq_ig_profile` (credit permitting).
- Designed cover.html → thumb.jpg. QA must pass (safe zones, ≥ −15 LUFS, no warnings). Look at frames before posting.

## 5. Publish (extra post)
- **Spacing rule:** never within 60 min of a calendar slot (10:00, 19:30) or another post. Allowed windows:
  08:00–09:00, 11:00–18:30, 20:30–22:30 IST. If the build finishes outside a window, wait (≤ 60 min) for the next one;
  if that is not possible within this run, leave the ready file with `"post_after"` and let the next trend run post it
  first (if still fresh).
- Ready file `otlo/ready/<date>-<HHMM>-trend.json` (`extra_slot: true`, scores, sources). Upload with
  `vidiq_video_upload` (public raw.githubusercontent.com URL of reel.mp4), `vidiq_instagram_publish_reel` on account
  29167885212872260 with caption.txt, write containerId to the ready file and push BEFORE continuing, continue the same
  container until PUBLISHED. Never a second container.
- Record: permalink in the ready file, a new calendar row (Series "OTLO Trend" or "OTLO News", Status Posted, sources one
  per line), `otlo/logs/<date>.md`.
- Max one extra post per run, two per day.

## 6. Learn (every run, credit-aware)
- `vidiq_balance` first. vidIQ analytics cost 5 credits a call (`vidiq_instagram_my_post_analytics`,
  `vidiq_instagram_my_account_analytics`). Keep ≥ 10 credits in reserve. **Evening run only, every other day, when
  balance ≥ 15:** one `vidiq_instagram_my_post_analytics` call (last_7_days, limit 25). Otherwise use the last numbers in
  insights.md. (Free alternative if Saumya connects Instagram to Metricool: use Metricool every run.)
- Append to `otlo/insights.md`: date, per-Reel views/watched %/skip/shares/saves/comments for new posts, what beat the
  account median and why, what flopped and why, and 1–3 concrete changes for the next Reels (hooks, length, topics,
  captions, keywords, hashtags, timing). Apply them in this run's Reel.
- Study 2–3 successful Gujarati/Indian creators or posts on the same topic (web search, public pages): note format,
  hook and length patterns. Never copy their script, footage or graphics.

## 7. Final reply (emailed to Saumya)
- Posted: "OTLO TREND: posted <permalink>", topic, why now, score table, sources (one per line), and one learning.
- Nothing posted: "OTLO TREND: nothing posted this run", the shortlist with scores and why each was skipped (short).
- Blocked: start "OTLO ACTION NEEDED:" with the exact step and what she should do.

Authorization (Saumya, 30 Nov 2026, in chat): she asked for these extra Reels to be researched, built and **published
immediately** when they meet the standards above. Uploading the Reel's own reel.mp4 to vidIQ and publishing it to
@otlo.gujarat are the approved steps; nothing beyond them.

See "Skills to use at each step" at the end of otlo/RUNBOOK.md: use the same skills here, especially trend-spotter, viral-hook-writer, ab-hook-tester and on-screen-text-writer.
