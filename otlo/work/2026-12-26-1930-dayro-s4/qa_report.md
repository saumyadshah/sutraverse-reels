# QA report: Dayro (Studio 4.0 remake)
- Duration 43.75 s; HyperFrames check 0 errors; reels check 13/0 failed (only warning: no subtitle track); music gain 0.45.
- Voice: single take (Sadaltager), pauses tightened, paced to 9.9 chars/s; wordtime 0 warnings. One shot per voice line.
- Layers: 3D stage with notes raining and piling (3 beats), real photos and footage (hand with notes, crowd, cow, schoolgirls), map pin + counter + split bar + sourced quote card, AI audience member (labelled), type.
- Frame review every 0.5 s (88 frames). Fixed: credits and cause circles overlapping subtitles.
- Facts kept from the verified 24 Dec version (PTI, IANS, DeshGujarat, Pioneer/NewsX) and re-checked: Khambhaliya is in Dwarka district (Odisha Bytes, DeshGujarat tweet); hostel = Gujarat Ahir Kanya Chhatralaya.
- Not perfect:
  - No free-licence photo of Praful Dave or Kirtidan Gadhvi exists, so the quote is a sourced card, not a face.
  - Cow and schoolgirl photos are representative stock (labelled), not from these events.
  - The 3D notes are plain coloured slips by design (no currency images).

## PREP re-check, 26 Dec 2026 14:20 IST (scheduled run)
- Caption: caption_lint (formula v5) failed on the old "Image & Design Credits" block (production words). Removed it (all photos Pixabay, no credit needed; honesty labels stay on screen). Lint now OK, 1,704 characters, 5 hashtags, [keywords] line.
- Sound: true peak was -1.4 dBTP (gate ≤ -1.5). Audio lowered 0.3 dB, video stream copied untouched: now -14.3 LUFS, -1.7 dBTP.
- cover_check.py OK. Contact sheet every 0.5 s re-reviewed (contact_05s.jpg, 88 frames): no cut or overlapping text, AI image labelled, end card clean.
- Tag verified today: @kirtidangadhviofficial (verified account, Kirtidan Gadhvi, 2.1M followers). Neutral tag only.
