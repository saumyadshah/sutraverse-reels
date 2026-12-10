# OTLO techniques adopted from reference study (principles only)
| Technique | Why | Built with | Since |
|---|---|---|---|
| 9+ visible changes per 10 s (camera moves, labels, layers; not only hard cuts) | refs 9.9 and 11.9; we were 3–4.6 | `study_ref.py` change-rate must be ≥ 9 on our export | 10 Dec |
| One "world" per Reel the camera travels through | AmdaVaat street | scene HTML with a wide `.wld` strip + camera tween | 10 Dec |
| Sticker tags on every key word | AmdaVaat | `.st-tag` (pop sound auto) | 10 Dec |
| One visual motif carries the film, used for transitions and the end ident | Otlo Talks dot | per-Reel design decision, logged in the scene plan | 10 Dec |
| Bilingual subtitles: Gujarati bold + small English | Otlo Talks | script.json `"subs": "bilingual"` | 10 Dec |
| Kinetic count words ("એક… બીજી… હજારો") | Otlo Talks | `.st-head` per word, `data-at` per spoken word | 10 Dec |
| Twist in the middle + utility test at the end | Otlo Talks | script arc rule in STUDIO §v4 | 10 Dec |
| Summary card + "next Reel" tease + collab DM strip | AmdaVaat | end scene before the ident | 10 Dec |
