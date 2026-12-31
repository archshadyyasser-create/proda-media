# Lama daily reel — runbook

One reel per Flow credit refresh (runs 04:17 and 13:17 Riyadh, see SCHEDULE in section 2). Shady asked for this to run end to end on its own:
generate in Google Flow, edit, voice, schedule on all platforms. He will not click anything.
Reply to him in Egyptian Arabic. No emojis in posts.

## 0. Start
- Clone: `git clone https://github.com/archshadyyasser-create/proda-media && cd proda-media` (push with `git -c push.negotiate=true push origin main`).
- Pick the first idea in `lama/auto/queue.json` with status `todo` (or `in_progress` from a failed run / `prepped` from yesterday's leftover credits — resume those first).
  Skip any status starting with `manual` (a chat session is producing it).
  Set it `in_progress`, commit. If fewer than 5 `todo` ideas remain, write 10 new ones in the same format
  (edit `make_queue.py`, rerun) — new angles: exhibitions, sculptures, Ramadan (deadline 20 Jan), Founding Day
  (15 Ramadan, deadline 31 Jan), furniture rental (~4,000 pieces), PRODA Architects interiors, tips/FAQ.
  After 20 Jan drop Ramadan booking angles; after 31 Jan drop Founding Day booking angles.
- WORKERS (Shady, 20 Dec 2026): every factory or site worker in any generated image or video wears a BLACK work vest with the PRODA logo on the chest (and back when seen). Write it in every prompt that has workers, and reject any shot where a worker's vest is missing, another colour, or carries a different logo or garbled text.
- Hard rules: no Christmas / Santa / nutcracker / winter-celebration imagery; never "ورشة/workshop" (always مصنع/factory);
  no real client names or logos; no invented numbers (allowed facts: factory in Riyadh, ~4,000 furniture pieces,
  fastest booth 24 h build + 9 h install, a 7-m chair for a mall opening, a 3-m Arabian horse sculpture (Shady confirmed 26 Dec 2026)); Lama is a digital host — never present her as a real employee.
  A number not on this list (even one already written in queue.json): keep it off the reel, cover and caption and ASK Shady in the run's message; once he confirms, add it to this list (Shady, 26 Dec 2026: «ابقى اسالني»).

## 0a. EVERY DAY ON EVERY PLATFORM (Shady, 22 Dec 2026: «اليوم مايعديش بدون ريلات واستوريهات ونشر على كل المنصات»)
- Every day must have: an Instagram reel (or at least a post), an Instagram story, TikTok, a YouTube Short, LinkedIn, and X (X is posted by its own
  scheduled task at 19:30; check calendar/X_LOG.md). Before producing, each run reads Metricool for the next 10 days (getScheduledPosts in 3-day
  ranges, the full range is too big) and lists the days missing a reel or a YouTube Short. Write the list in LOG.md.
- Order of work: 1) an idea with status `reshoot`, `in_progress` or `prepped` whose slot is a gap day; 2) the earliest `todo` whose slot is a gap
  day at least 1 day ahead; 3) the earliest other `todo`. Two reels in one run when credits allow.
- If a gap day is 2 days away or less and no reel can pass QA in time, fill it the same day with a fallback, never leave it empty: a YouTube Short
  (and TikTok) of an already approved PRODA video that has not been on that platform, or a finished hook reel (ideas/HOOKS.md) that passed QA.
- Never pull a scheduled reel without a replacement ready for that evening, unless Shady asks for it or it breaks a hard rule.
- 22 Dec decision (Shady left it to Claude): the old-style Lama reels of 23 Dec (lantern) and 24 Dec (brief checklist) stay live, because pulling them
  would leave those evenings empty. furniture-warehouse (17 Jan) stays as a fallback until a new-style version passes, then replace its media.
  Gap days found on 22 Dec: 31 Dec (18:00 is now reserved for the booth teardown film, see CALENDAR.md; do not fill it), 3 Jan (tent reshoot), 4 Jan
  (ramadan-restaurant-facade), and the Lama slots of 6, 8, 10, 11, 12 and 14 Jan.

## 0b. DIRECTION — shoot it like a TV ad (Shady, 22 Dec 2026, rejected the tent reel: "واقفة طول الفيديو… الكادرات كلها مركزة على لمى مش على المحتوى")
Standing rule for every Lama reel from now on. It wins over older lines below that assume a static, face-centred talking head.
- The PRODUCT is the star, Lama is the guide. At least half of the reel's seconds show the thing we sell (the tent, lanterns, booth, sculpture,
  factory, stock, install crew) as the main subject, not as a background behind her face.
- Vary the framing like a TV commercial: every reel mixes at least one WIDE (the whole space, establishing), one MEDIUM, and two CLOSE/DETAIL
  shots (hands, materials, lantern cut-work, a dallah being poured, a CNC cutting). Never two shots in a row with the same size and subject.
  Write the size of each shot (wide / medium / close / detail / insert) in the shot plan before making frames.
- Lama MOVES: walking into the space toward a slow dolly-back camera, turning to present something with an open hand, walking past the
  product while the camera tracks, sitting down in the majlis. No more than one shot where she just stands still and talks.
- Camera moves are allowed and wanted (slow dolly in/out, tracking, gentle crane/orbit, rack focus to the product). "Locked-off tripod" is now
  only for shots that need it. Keep every move slow and smooth; no whip pans inside a dialogue line.
- Voice over content: a line may play over product shots (J/L cut): make the Lama talking take, use its audio, and show her face only for
  part of it, then cut to the detail shots while she keeps talking. The words she says on camera still pass check_speech + phone_sync;
  lines heard over b-roll still pass the word checks and the pitch/similarity checks.
- Walking/talking shots: her face may be smaller than 1/6 of the frame (down to about 1/10) when she walks toward camera, but phone_sync must
  still pass; if lips cannot be judged, use that take only as b-roll and put the line over it as voice over.
- DIRECTOR NOTES (Shady, 25 Dec 2026: «المهم انك تستغل اللي اتعلمته»): if the idea in queue.json has `director_notes`, that is the shot plan.
  Follow its shot order, sizes, moves and line placement; change a shot only to pass QA or a hard rule, and write the change and why in LOG.md.
  If it has `line_fix`, use the fixed line (still run line_check and the rest of 0d). Name the techniques you used in LOG.md.
- Before writing prompts for a new reel, read `lama/DIRECTING.md` (lessons from real ads, updated by the ad-study task) and copy at least one
  technique from it into the shot plan; name it in LOG.md.

## 0f. THE BAR TO KEEP (Shady, 27 Dec 2026, on founding-souq-office: «المستوى اتطور كتير عن الاول كمل على المستوى ده من التطوير استمر»)
founding-souq-office (10 Jan, lama/auto/out/founding-souq-office/make.py) is the reference reel. Every new reel matches it or goes beyond it:
- 8 or more real motion inserts (3 s Omni Flash from free Nano Banana frames), one insert per spoken word in list lines, a small hand action as the opener (doors opening) before the wide hook, people beats (staff, gahwa) between product details, the hook's own tail or another locked shot of it as the bookend.
- Lama on camera only where her lips can be cut on closed or neutral frames; the rest of each line plays as voice-over over the product. Every on-camera shot at least ~2.8 s when the take allows.
- Before a take is accepted: both large Whisper models on the take AND on the final mix, phone_sync, check_speech, mouth contact sheet looked at, and say_check on FULL lines (prefix + variant + rest of the line, never one word alone). Any prothetic vowel, k/g or other extra sound = reject, even if the pitch is the best.
- Cut frames measured with mediapipe on the final file (eyes open, lips closed or neutral smile on both sides of every Lama cut); move the in-point by whole frames past any blink.
- When a line keeps failing on one sound, rewrite the line around it (قبل -> لين) instead of retaking the same words.
- Keep improving: each run adds one new technique from DIRECTING.md or one new automatic check, and names it in LOG.md.

## 0g. FEWER LAMA CLOSE-UPS, MORE LOOKS (Shady, 27 Dec 2026: «قلل شوية من كلوزات لمى... هات جسمها كامل من بعيد شوية... ونوع في اللوكات... مش عاوز الناس تزهق من شكلها»)
Wins over older lines that ask for a face-centred medium shot.
- At most ONE Lama shot per reel framed on her face / head-and-shoulders. Her other shots are wide or full-body: head to feet in frame, the place around her, face about 1/8-1/10 of the frame height.
- Whenever she walks or moves (walking in, walking past the product, turning to present it), frame her full body from a distance (24-35 mm, 4-6 m away), never a chest-up close-up.
- Lip sync still decides: a full-body take whose lips cannot be judged is used for the part of the line where her mouth is not the point (VO over her walking), and the words she visibly says go on the one closer shot. phone_sync must still pass on every on-camera line.
- Start frames: describe the wide/full-body framing first; for the closer shot use the FACE SIZE method in section 2.
- LOOKS: vary as much as possible. Never the same look on two Lama reels in a row, even inside a season (alternate F with another look between Founding Day reels; G stays the only look for Ramadan ads). Shady liked two looks in particular, use them often: G (light chiffon tarha draped loosely over her hair) for Ramadan ads, and the hair-up look B (sleek low bun; C low ponytail is the factory variant). Write the look of every reel in LOG.md and check the last two reels before picking.

## 0e. REAL MOTION, NO STILL PUSH-INS (Shady, 25 Dec 2026: «ليه كل اللقطات صور… كنت اتمنى يكون فيه حركات مش بس صور»)
- Every shot in a Lama reel is a real generated video clip with visible motion (hands working, machine cutting, people walking, camera
  dolly/orbit/crane, lights switching on). Never a still image with a slow zoom (no zoompan "push-in" inserts), even for 1 s inserts.
- Inserts are 3 s Omni Flash clips (9 credits) made from a free Nano Banana start frame; write one clear physical action per insert.
  Use only the best 1-1.5 s in the edit. Budget per reel: ~10 inserts (~90 credits) + Lama takes (~45) = 3 accounts; so one new reel
  per day plus retakes, and spend leftovers on the next reel's inserts.
- Already scheduled reels with still inserts (proda-architects 1 Jan, ramadan-photo-spot 7 Jan) have status `reshoot` in queue.json: they are
  the FIRST job of the next runs, before any new reel (1 Jan first). Inserts only: keep the Lama takes; rebuild, and replace the media in the same
  Metricool posts (updateScheduledPost with the full original content), then read back and set the status back to `scheduled`.

## 0c. PRONUNCIATION (Shady, 22 Dec 2026: «شركتك» was said "sharkatak")
- Write every line with full tashkeel in the prompt (e.g. «شَرِكَتَك» = sharikatak, never sharkatak).
- After Whisper, run `python3 tools/lama/say_check.py clip.mp4 "<romanized words before>" <correct> <wrong variants>` for every word that has a
  common wrong form (dropped or added vowels, ك/ق, ض/ظ). The correct variant must have the highest score; otherwise regenerate.
  Whisper does NOT catch these (it heard شركتك as right).

## 0d. SCRIPT PRE-FLIGHT — no credit before the line is proven (Shady, 23 Dec 2026: «راجع الاسكريبت مليون مرة، بنحرق كريديت كتير باخطاء ملهاش لازمة»)
Standing rule for every dialogue take (Lama, Dal, any voice made in Flow). It wins over any faster habit below.
1. The spoken line lives in ONE place (queue.json `line_ar` or the make script). Copy it from there into the prompt; never retype it.
2. `python3 tools/lama/line_check.py "<exact line with tashkeel>"` must print OK. It blocks banned words (شركتك, ورشة), tanween and
   formal case endings before attached pronouns (مَقَرِّكُم was spoken maqarrikum on 23 Dec). Write tashkeel for the SPOKEN SAUDI form only.
3. Write the line romanized as it must be heard (e.g. khaymat ramadaan daakhil maqarrkum) in the queue note before generating, and read the
   Arabic once more against it, word by word: every shadda, every vowel, nothing formal.
4. Zoom on the prompt box before pressing Enter and compare the Arabic there with the line from step 1, letter by letter.
5. After the take: if ANY check (whisper large-v3, turbo, say_check of same-length variants, phone_sync) hears a different word or an extra
   vowel, the take is rejected. No "close enough".
6. Never retake the same failure twice without changing its cause (the line, the tashkeel or the prompt). Every new failure goes into
   line_check.py BANNED or its rules the same day.
7. Daytime check that costs nothing: when in doubt about a word, rewrite the line with simpler words before spending credits.
8. Length (29 Dec 2026): a 4-item list line read with "rising intonation" ran past a 4 s clip and lost its last syllable (wal-waajha). For list lines ask for "a brisk lively pace with no pauses" and "the whole line within the first three seconds", or use 5 s. After every take check that the voice has ended at least 0.2 s before the clip ends.

## 1. Start frames (images)
- Idea 1 (ramadan-lantern-6m): the lantern look (laser-cut gold metal, not foam) was shown to Shady on 15 Dec. Its two preview images are in Flow
  /u/0/ project d76dd95e-cc46-4487-ada8-3cb6702ac971 (edit ids ce641774-d949-400d-a846-e69166e1cf93 = mall atrium,
  59ac0be8-8c09-4073-9e9c-edb4840c6ca9 = factory frame + laser cutter). Use the mall one as the hook start frame and keep
  the same lantern design in every shot.
- Flow images (Nano Banana 3) cost 0 credits.
- Lama refs: `lama/ref/lama_face.png`, `lama/ref/lama_full.png` (long dark wavy hair, no hijab, open black abaya-style
  long coat over a cream top and cream trousers). Keep her identical in every frame.
- Make one 9:16 start frame per shot in Flow (Nano Banana image, uses the refs as ingredients) on account u/1 or u/2.
  Check the credit counter before and after the first image; if images cost credits, make the frames in Gemini or ChatGPT instead.
- Photoreal, real light, slightly imperfect; no text, no logos, no signs. The hook shot (shot 1) has no Lama.
- LOOK PER REEL (Shady, 20 Dec, angry that every reel still showed the base outfit): every idea in queue.json has a `look` field; use it in every shot. Never the same look on two Lama reels in a row, except G (Ramadan) or F (Founding Day) when the subject forces it. Look A is the exception, not the default. New ideas get a look when they are written. Write the look in LOG.md.
- LOOKS (16 Dec): Lama rotates outfits and hair from `lama/ref/looks/` (see its README). Face and body never change. Always a long abaya,
  never a jacket or coat. One look per reel, the same look in every shot. Ramadan ads: look G only (loose tarha, not pinned or tied).
  Approved by Shady 16 Dec. Pick by subject (README "Best for"), else rotate A B D E weekly. Add LOOK_<x> from IndexedDB as an ingredient.
- Look at every frame (Read the image) before using it; redo any with a wrong face/outfit, extra fingers, text, or a Christmas look.

## 2. Video in Flow
- FIRST read `flow/PLAN.md` (shared by every task that uses Flow: priorities, daily rhythm, refresh times) and claim the accounts you will use in `flow/LEDGER.md` (push) before generating. Work in your own tab. In the avatar menu never click below the credits card ("Sign out of all accounts" logged every account out on 20 Dec).
- Domain is now https://flow.google.com (old labs.google redirects). Accounts in the built-in browser (checked 20 Dec 2026;
  Shady added two new ones that day). Credits and refresh time show in the avatar menu inside a project (Riyadh time):
  | /u/ | account | refresh |
  |---|---|---|
  | 0 | info@proda-sa.com | "AI credits", no time shown (was 2 all day on 20 Dec) |
  | 1 | arch.shady.yasser@gmail.com | 03:50 |
  | 2 | shady.y.ksa@gmail.com | 13:03 |
  | 3 | sh.yasser@proda-sa.com | "AI credits", refreshed overnight (50 on 20 Dec morning) |
  | 4 | proda.smedia@gmail.com (new) | 11:54 |
  | 5 | jemyted69@gmail.com (new) | 11:55 |
  NEVER click the avatar / "Google Account" button by script: it is a link to Google's sign-out options, and Shady's accounts got signed out on 20 Dec. Read credits only from the settings menu ("Generating will use N credits" plus the insufficient-credits warning), and never press anything in an account menu.
  Always confirm the account name in the avatar menu before generating: the /u/N order can change when an account signs in again.
  If one asks "Verify it's you", skip it (never type a password) and tell Shady in one line.
- SCHEDULE (20 Dec 2026, Shady: use the new accounts and run the jobs with the daily refresh times): this task runs twice a day,
  04:17 (after /u/1 refreshes; also spend what is left on /u/2-/u/5 before their own refresh) and 13:17 (after /u/4, /u/5
  and /u/2 refresh). Each run: check every account's credits, finish `prepped`/`in_progress` ideas, then produce the next ones,
  until every account is below 12 credits. Never leave credits on an account whose refresh comes before the next run.
- Free plan: 50 credits/day per account. Omni Flash 720p = 3 credits/s (4 s = 12, 5 s = 15, 6 s = 18).
  A reel is ~23 s = ~69 credits; the rest is for retakes (regenerate freely until every shot passes QA). Flow blocks free generations ~17:00–20:00 Riyadh.
- Mode: Frames (Start = the shot's frame), 9:16, Omni Flash, duration = shot `sec`.
- Prompt template (English, see the veo-prompts skill):
  `Single continuous unbroken shot, no scene cuts. Locked-off static camera on a tripod: framing stays exactly as in the
  start frame. Photorealistic, 24fps natural motion blur. Keep the woman, her outfit and the setting exactly as in the
  start frame. <action>. Right away she looks into the camera and says clearly at a natural pace in Saudi Arabic dialect:
  "<line_ar>" She says the line only once, then keeps her lips naturally closed with a confident smile.
  Crisp isolated foreground dialogue, no background music. Clean pure cinema frame with zero text, no subtitles, no captions, no logos.`
  Hook shots: no dialogue; describe the visual event + one SFX + ambience, "No dialogue."
- Uploading a frame: fetch the image from raw GitHub inside the page and drop it on the page with a synthetic DragEvent
  (DataTransfer with a File). Then pick it as Start.
- DOWNLOAD — built-in browser only (Shady, 15 Dec: "rely on your own browser always"; he must never have to click Save):
  Flow's Download builds the clip as a blob in the page and clicks a hidden <a download>. In the built-in browser run
  FLOW_JS_INSTALL from tools/lama/flow_pull.py (cancels that click, keeps the blob -> no Save dialog on his PC), then
  right-click the clip tile -> Download (-> 720p if a submenu shows), run FLOW_JS_PREP, then FLOW_JS_CHUNK for each chunk
  (~250 KB base64 each, ~18 per 5 s clip; each result is saved to a file) and rebuild with
  `python3 tools/lama/flow_pull.py shots/sN.mp4 <chunk files in order>`. Check the byte count. Verified byte-exact 15 Dec.
  Re-run FLOW_JS_INSTALL after every page navigation. Never use the Download menu without it installed.
  IMAGES: never use an image's Download (it bypasses the interceptor and saves a file on Shady's PC). Get a full-size frame with
  fetch(tile.src with '=s512-rw?authuser=N' replaced by '=s0?authuser=N'), keep it in IndexedDB (same origin for all /u/N/), drop it on the target project.
  sh.yasser (u/3) downloads work with this method too (15 Dec).
  All four accounts can be used for video (u/0 info@, u/1 arch, u/2 shady.y.ksa, u/3 sh.yasser@proda-sa.com).
  Do not use Claude in Chrome. Credits refresh at different times per account (arch 03:50, shady.y.ksa 13:03; check
  the others in the avatar menu): spend each account's credits before ITS refresh time.
- FASTER, 16 Dec: paste tools/lama/flow_helper.js after every page load. It holds the interceptor, `_dl()` (720p -> gzip + SHA-256, about half the
  chunks), `_c(i)` and `_drop([...keys])` for frames in IndexedDB `lama_frames`. Pull 3 chunks per browser_batch (more is truncated), rebuild with
  `python3 tools/lama/flow_rebuild.py shots/sN.mp4 <sha>`. The download submenu opens only after two or three hovers on "Download".
  Open one tab per account (tabs_create + navigate; preview_start reuses the same tab). Credits: avatar menu inside a project.
  19 Dec: on u/3 an image generation FAILED ("unusual activity ... browser extensions that modify the page") while the interceptor was
  installed. Generate with a clean page (reload first) and paste flow_helper.js only right before downloading, after all jobs of that tab are submitted.
- CONTEXT MENUS (21 Dec): right-click a tile, take a screenshot, THEN click "Add to prompt" or "Animate" where the screenshot shows it. Never click a menu blind: it moves,
  and one row off is "Download" (Save dialog on Shady's PC). The first click is often ignored; look again before clicking twice. "Animate" puts the tile in the Start slot.
- FACE SIZE (21 Dec): Nano Banana makes Lama too small when the scene is described with her. Make the wide frame first, add it as the only reference and ask "the same scene,
  but the camera has moved much closer ... her face is about one fifth of the frame height". Worked 4 times out of 4.
- PULLING CLIPS (21 Dec): use tagged chunks `window._k` and tools/lama/flow_rebuild2.py; make the last batch 3 chunks too (a small result comes back inline and is not saved).
- Whisper large models: `python3 tools/lama/words.py clip.mp4 ...` (decodes with ffmpeg; faster-whisper's own decoder is broken with the current PyAV).
- Moving a frame image to another account: in the built-in browser, fetch the tile's /asb/...=s0 URL on the source
  account page, keep it as a dataURL in localStorage, open the target account's project and drop it on the
  composer's parent DIV with a synthetic DragEvent.

## 2b. Use ALL the credits, every day (Shady's rule, 15 Dec)
- Credits that are not used before the daily refresh are lost. After today's reel passes QA and is scheduled, keep
  going on every account that still has >= 12 credits: produce the shots of the NEXT `todo` idea (frames + clips that
  pass QA), save them to `lama/auto/out/<slug>/shots/` in the repo, set that idea's status to `prepped` with a note of
  which shots are done, and push. The next run finishes a `prepped` idea first (only the missing shots), then starts
  a new one, so one run can schedule two reels.
- Never schedule two Lama reels on the same day; an extra reel keeps its own slot from queue.json.

## 3. QA per shot — Shady wants ZERO mistakes in what Lama says and in lip sync
- Omni often opens Lama's mouth ~0.3-0.6 s BEFORE the voice starts. Plot mouth vs voice (see LOG 15 Dec) and set the
  shot's `in` to just before the first syllable; re-run check_speech.py on the trimmed clip (ffmpeg -ss in).
- Najdi speech: the masculine suffix -ه is spoken -ah (ونركّبه = wanrakkbah); Whisper writes it ونركبها. That is correct
  dialect, not a wrong word; keep the standard spelling in the subtitle.
- LETTER-LEVEL CHECK (16 Dec): `python3 tools/lama/phone_sync.py clip.mp4 "<line romanized as spoken>"`. It times every letter in the voice and
  demands closed lips on every b/m plus a best lip offset within 90 ms. It failed test clips that were broken on purpose by 250-300 ms, so it is the
  deciding test when check_speech.py fails only on corr/lag (e.g. a line with no word starting with ب/م). Lips lead the voice by 40-80 ms in good clips.
- Confirm words with whisper large-v3 AND large-v3-turbo too: medium dropped the first syllable of «للمقرات» and the ending of «نقصّه».
Run on every dialogue shot BEFORE using it, and again on the final reel:
- `python3 tools/lama/check_speech.py shots/sN.mp4 "<line_ar>"` (setup lines are in its header).
  It whispers the clip, matches every scripted word (dialect spelling tolerated), and scores lip sync.
- FAIL on words = regenerate the shot (change nothing in the line; add "says every word clearly" and slow the pace).
- The openness correlation is unreliable when Lama talks through a parted-lip smile (15 Dec: it reported +417 ms on in-sync clips).
  check_speech.py now also tests bilabial anchors (every ب/م word must show closed lips at zero offset). Never slip audio vs video
  on the strength of the corr alone; trust the anchors + your own look.
- FAIL on lip sync = make a mouth contact sheet at the word times (ffmpeg fps=6 crop on her face, tile) and LOOK.
  If the mouth visibly does not match the words, or she talks while turned away, regenerate. Only a measurement
  artifact (face too small/turned with closed mouth) may pass, and you must say why in LOG.md.
- Prompts must keep her face clear: medium shot, facing camera, face at least ~1/6 of frame height, no turning away
  while she speaks, no hands over the mouth. She starts speaking within 0.3 s and stops with closed lips.
- Also check: face/outfit identical to the refs, correct hands, no text/subtitles/logos in the frame, no camera push/warp,
  no Christmas look, the object is physically believable (a lantern is laser-cut metal or CNC wood, not foam; a big
  sculpture is foam + fiberglass).
- After the voice changer (step 4) run check_speech.py again with `--audio` on the converted track for each shot.
- Final reel: whisper the whole file and compare to all lines in order; look at a frame at every subtitle cue.

### 3b. Edit QA that the 20 Dec sketch-to-3d reel failed (Shady: cuts "مخطوفة وغريبة", «ونصنّعه لك» pronounced wrong)
- CUT POINTS: at the last frame before every cut and the first frame after it, Lama's eyes are open (no blink) and her mouth is closed or in a neutral smile. Measure it (mediapipe eye/lip gap at those frames) and LOOK at a strip of both frames for every cut; move the in/out by whole frames until it holds.
- HOLD: every dialogue shot keeps at least 0.35 s after the last syllable with closed lips before the cut; no shot shorter than 2.8 s. Never cut while she moves her hands or head.
- NO JUMP CUTS: two shots in a row in the same place must not just change size (wide to close of the same booth reads as a glitch). Make it one continuous take with both lines (8 s), or a clearly different angle and background.
- PRONUNCIATION: Whisper normalises dialect and accepted a wrong «ونصنعه». In every prompt write the line with tashkeel on every shadda and ending (e.g. «صَمِّمْ مَعَنا، وِنْصَنِّعَه لَك»), and run phone_sync with the exact romanised line; any word with aligner confidence far below the rest = regenerate. If a line has a hard cluster, rewrite it simpler before generating.
- The whole reel plays at 1x in a frame strip of every 0.25 s before scheduling; anything that looks wrong to you is wrong.

## 4. Voice — flow-native is now the DEFAULT (AI radar, 20 Dec 2026)
The trial below is finished: flow-native passed on all 5 reels made since 15 Dec (lantern, booth-3-mistakes, logo-sculpture,
furniture-warehouse, brief-checklist). From now on: native Flow dialogue only, one fixed voice description in every prompt,
check_speech + phone_sync + pitch/similarity as before. If a shot's voice fails, REGENERATE the shot in Flow (do not reach for
ElevenLabs). Keep pitch medians within ~12% between neighbouring shots; if a shot drifts, regenerate it rather than accepting it.
ElevenLabs Creator ends its period 5 Jan 2027 21:01 UTC (17,690 credits left on 27 Dec). Free sources now cover every job it did
(AI radar 20 + 27 Dec) — use them, not ElevenLabs, for all new work:
- Lama on camera: Flow native dialogue (above).
- Standalone voice (Dal, film narration, group/brand video VO): Gemini TTS in AI Studio, voice Nika — ai-radar/gemini-tts.md
  (Shady 20 Dec: "much more real" than ElevenLabs). Whisper large-v3 + turbo on every line.
- Music: PRODA's own oud tracks in tools/lama/music first; new tracks from Lyria 4 in Flow Music (free daily credits) — ai-radar/flow-music-lyria4.md.
- Sound effects outside Flow clips (HyperFrames films, endcards, sonic logo, a weak native clip): OpenAI Sound in ChatGPT Plus,
  one short clip per sound, assembled by us — ai-radar/openai-sound.md.
ElevenLabs only if Shady asks for it by name, until he decides on the cancellation.

(Trial notes kept for history:)
Shady does not want money wasted. ElevenLabs Creator renews ~6 Jan 2027 (about 24,700 credits left on 15 Dec, ~220 per reel).
- TRIAL (ideas 1–3): generate Lama's dialogue natively in Flow with ONE fixed voice for all shots (Ingredients mode with
  Lama's ref image + the same built-in voice preset every time, if Flow offers presets; otherwise the same voice
  description in every prompt: "warm, confident young Saudi woman, natural Najdi accent, medium pace").
  Then judge the native track: check_speech.py PASS on every shot, same voice timbre across shots (compare by ear-proxy:
  pitch median within ~10% between shots, and your own listening via the transcript/energy), natural Saudi accent.
  - If it passes: use the native track, skip ElevenLabs, write "voice: flow-native PASS" in LOG.md.
  - If it fails: ElevenLabs voice changer (model `eleven_multilingual_sts_v2`, voice Noura `rW7uwwRaxyvZHzBOTZYF`,
    one take), then `python3 tools/lama/sibfix.py lama dialog_native.wav dialog_sts.wav dialog_fix.wav`.
- After 3 trial reels, if flow-native passed at least 2 of 3, tell Shady in one line that ElevenLabs is no longer
  needed before its renewal date and that you can cancel it for him (he must approve a cancellation).
- Never let the voice change between shots of the same reel. Whisper the final track again.

## 5. Edit
- Endcard: copy `tools/lama/endcard/`, set the Arabic slogan to the idea's `title_ar` if it fits one line, else keep
  "مجسمك… من الفكرة للواقع"-style short line; English line + "0594440909 · proda-sa.com". Render with the
  hyperframes skill (`plugin-cli.mjs render`), 1080x1920, 4.4 s.
- Write `spec.json` (see header of `tools/lama/build_reel.py`): shot in-points trimmed to the speech, subtitles a/b from
  whisper, Arabic = line_ar, English = sub_en; hook shot mode `sfx`, `loud_shot` = 0.
- Shot lengths must be multiples of 1/30 s (write 115/30, not 3.85) and in-points should sit on a 24 fps frame (n/24). Until 16 Dec the builder rounded
  each shot up a frame, so the picture slid up to 140 ms behind the voice by the last shot; build_reel.py now cuts exact frames and refuses other lengths.
- Music: prefer PRODA's own oud tracks in tools/lama/music (PRODA_Andalus_03_Calm_VO_Full, +4.8 dB) over the generic warm_corporate.
- `python3 tools/lama/build_reel.py spec.json PRODA_Lama_<slug>.mp4`
- Check: frames at every cue (no text collisions; subimg.py asserts), loudness ≈ -14 LUFS, whisper the final file,
  no black first frame.
- Cover + story: `python3 tools/lama/covers.py <clean frame of a Lama shot, without subtitles> "<title_ar>" "<title_en>" cover.jpg story.jpg`.
  Look at both. Text and logo now stay inside Instagram's grid crop (y 270-1650); add --one-line when a short title would cover the face or object.

## 6. Save and host
- Push `lama/auto/out/<slug>/` (mp4, cover, story) to the repo; check each raw URL returns 200.
- Save mp4 + cover to the external SSD (Shady, 31 Dec 2026): `E:\PRODA Studio\02_Output\PRODA Lama Daily\<slug>\` (device_commit_files).
  This replaces every older `C:\Users\shady\Videos\PRODA Studio` path, the one in the scheduled task's own text included: never leave studio files on the PC.
  If the folder is not connected, request `E:\PRODA Studio` once with device_request_folder_access. If the drive is unplugged or access is not given, do not save on C: and do not wait: the repo copy is enough, write "E: copy pending" in LOG.md, and the next run copies it. A new version replaces the old one. Files over 25 MB: SendUserFile first, then commit by its fileUuid.

## 7. Schedule (Metricool, blogId 8132934, Asia/Riyadh)
- Publish date: the idea's `slot` in queue.json, 18:00 (story 18:30). The whole PRODA calendar was rebuilt on 16 Dec: read `calendar/CALENDAR.md` first; its times win. Work on ideas in slot order (queue.json is sorted
  by slot): first a `prepped` / `in_progress` one, else the earliest `todo` whose slot is at least 1 day ahead.
  Slots were set on 15 Dec so that no Lama reel shares a day with another post about the same subject.
- SAME-TOPIC RULE (Shady, 15 Dec: no repeating the same subject on the same day): before creating the posts, read
  that day and the day before/after with getScheduledPosts. If any other post (any platform, LinkedIn included) is
  about the same subject (e.g. lantern, crescent, tent/ghabga, restaurant facade, souq, majlis, horse/Founding Day
  symbols, stage, deadline, booth), move this reel to the nearest day without that subject, and change the slot in
  queue.json. The same post on several platforms the same day is fine; two different posts on one subject are not.
- TIME CLASH: one evening reel a day. The «وين دال؟» episodes hold 18:00 on 26 and 29 Dec and 2, 5, 9, 13, 16 Jan; no idea has a slot on those days, so keep it that way. If 18:00 is taken anyway, move the reel to the nearest free evening, not to another hour.
- Post A: providers instagram + tiktok + youtube. instagramData {type REEL, isAiGenerated true}, tiktokData {title, isAigc true,
  privacyOption PUBLIC_TO_EVERYONE}, youtubeData {type short, title "<title_ar> | برودا #shorts", madeForKids false,
  isAiGeneratedContent true, category HOWTO_STYLE}, videoThumbnailUrl = cover. Caption: Saudi dialect 2–3 lines +
  one short English line + "واتساب 0594440909" + 5–8 hashtags (Arabic + English, always include #برودا #PRODA).
  SEARCH LINE (18 Dec 2026, see calendar/CALENDAR.md "Search line"): the caption's first line holds the plain phrase a buyer
  would type: service + place type + city (e.g. «مجسمات فايبر للمولات في الرياض»), and 1–2 hashtags repeat it.
- Post B: instagram STORY at 18:30, media = story.jpg, no text, isAiGenerated true.
- Post C (only when that day has no other LinkedIn post; one LinkedIn post a day at most): linkedin at 11:00, فصحى + English, hashtags, and NEVER the character "|" (it cuts the
  post on LinkedIn); linkedinData {type post, previewIncluded true}.
- Read back the created posts (getScheduledPosts) and confirm hashtags + AI flags are there.

## 8. Close
- Mark the idea `scheduled` with the dates and Metricool ids in queue.json, append a line to `lama/auto/LOG.md`, push.
- SendUserMessage to Shady (Egyptian Arabic, 3–4 lines): the reel name, when it goes up, and attach the mp4 with SendUserFile.
- If something blocked the run (credits, sign-in, offline PC), say so in one line and schedule a retry with send_later
  in 3 hours (max 2 retries per day), keeping the idea `in_progress`.

## Reel covers: Instagram profile grid crop (Shady, 16 Dec: text cut on covers = fatal mistake)
- The Instagram AND TikTok profile grids show every reel cover cropped to 3:4 from the centre: on a 1080x1920 cover only y 240-1680 is visible.
- Every title, subtitle, logo and price tag on a reel cover must sit inside y 270-1650 (30 px margin). Anything outside must be pure background.
- Before scheduling any reel (Lama, Dal, campaigns, films), make a preview with the crop lines drawn and look at it:
  `python3 tools/cover_gridcheck.py cover.jpg` writes cover_gridcheck.jpg. Fix the cover if any text touches the dark area.
- Covers of already published reels can only be changed in the Instagram phone app (reel > ... > Edit > Edit cover > Add from camera roll).
