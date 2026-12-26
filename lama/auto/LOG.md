# Lama daily reel log

## 15 Dec 2026 (manual, in chat) — idea 1 ramadan-lantern-6m -> scheduled
- Shots: S1 hook (info@, 4 s), S2b (arch, 5 s retake, in 0.58), S3 (info@, 5 s), S4 (arch, 6 s, in 0.58). Earlier S2 (lip corr 0.24 after trim) dropped;
  S4 on sh.yasser not downloadable (not in Chrome); S4 retake on shady.y.ksa kept as spare (corr 0.35).
- check_speech on trimmed shots: S2b PASS 0.47, S3 PASS 0.54, S4 PASS 0.48. Full reel whisper: all lines in order.
- Voice: flow-native PASS (one voice description in every prompt; pitch medians 254/239/232 Hz, within 10%). Trial 1 of 3.
- Reel 20.2 s, -13.3 LUFS. Metricool 468590295 (IG/TT/YT 17 Dec 20:30), story 468590357 (20:35).
- 15 Dec ~02:15: leftover credits used on idea 2 (booth-3-mistakes): hook + shot 3 candidate saved; shot 2 take failed lip sync (corr 0.14). Credits left: arch 5, shady.y.ksa 2, info ~8; sh.yasser ~32 unused (not downloadable).

## 15 Dec 2026 04:08 (scheduled run) — idea 2 booth-3-mistakes -> scheduled 18 Dec
- SAME-TOPIC RULE: a booth reel is already on 16 Dec 20:30 ("جناحك يبدأ بفكرة"), so 17 Dec was not allowed. Moved to 18 Dec; booth-timeline moved 18 -> 24 Dec.
- New frames (Nano Banana 3, u/2, free): f4 dim flat-lit booth, f5 bright busy booth. Video on Omni 1.2 Flash 720p 5 s: arch s2/s4/s5 (45 cr), sh.yasser s2 x2 (30 cr).
- Lip sync: check_speech's openness corr misread every clip (s2 takes negative at 0, s3/s5 "best" at +417 ms). Bilabial anchors (ب/م words) showed lips fully
  closed at 0 offset in all clips (gap <= 0.007 vs median 0.035-0.066) and mostly open at +417 ms -> clips are natively in sync; a +417 ms slip would have broken them.
  Added the anchor test to check_speech.py. Final trimmed shots: s2 (take B) PASS 4/4 anchors, s3 PASS 2/2, s4 PASS corr 0.34 + 1/1, s5 PASS 2/2; words 1.0 on all.
  Mouth frames looked at for every shot. Full reel whisper: all 29 words in order, match 1.0.
- Voice: flow-native PASS (pitch medians 267/263/281/276 Hz, spread 6.6%). Trial 2 of 3 passed.
- Reel 22.9 s, -13.6 LUFS, TP -0.7. Metricool 468738704 (IG/TT/YT 18 Dec 20:30), story 468738721 (20:35). Saved to PC 02_Output\PRODA Lama Daily\booth-3-mistakes.
- Mistake: an image Download in Flow (1K) does NOT go through the blob interceptor ("Your image has been downloaded" - likely saved one jpg to Shady's Downloads). Never use image Download; fetch frames with the tile src (=s0?authuser=N).
- Credits left: arch 5, sh.yasser 2, info 8, shady.y.ksa 2 (refresh 13:03) -> none >= 12, so no shots for the next idea this run.
- 15 Dec ~05:20 (Shady asked in chat to use all credits): no account had >= 12 credits, so only free frames were made for logo-sculpture (all 5, see its queue note).
  Free image cap: u/2 and u/0 returned "You've reached your usage limit" after ~10 images each (not charged). Follow-up set for 13:10 to spend shady.y.ksa's 50.
- 15 Dec 13:10 follow-up: blocked, the PC bridge (built-in browser) was not connected to the session. No clips made. shady.y.ksa's 50 credits (cycle 13:03 -> 13:03) stay
  for the 16 Dec 03:50 run, which must spend them on logo-sculpture before 13:03 together with arch's 50 (prepped idea first).
- 15 Dec ~15:00 (PC back): logo-sculpture s2/s3/s4 generated on shady.y.ksa (45 cr). One Flow Download click went out before the interceptor was
  re-installed (page had been reloaded) -> one clip may be in Shady's Downloads; ALWAYS re-run FLOW_JS_INSTALL after any navigation, even "back".
  Narrow pane layout: the tile menu's Download downloads directly (no 720p submenu). Shady then said he doesn't like the emblem -> idea on hold, 4 alternatives proposed.
- 15 Dec ~16:00: Shady shared sculpture references (abstract, large). Made 4 original concepts on sh.yasser; he liked faceted pair + balanced stones,
  chose balanced stones for the 19 Dec reel with a new script (title «مجسم يغيّر الاستقبال كله»). New frames on arch (free). Emblem clips (45 cr) discarded.

## 16 Dec 2026 04:11 (scheduled run) — idea 6 logo-sculpture -> scheduled 19 Dec 12:30
- Credits at start: arch 50, info@ 50, sh.yasser 50, shady.y.ksa 5 (refresh 13:03). At end: none >= 12 (about 5 / 2 / 5 / 5).
- Clips: s2 s3 s4 (arch), s1 hook + s5 + s5b (info@; first hook timed out and was refunded), s4b (sh.yasser). Dropped: s4 (voice timbre off, 0.70 similarity) and s5 (first syllable of «للمقرات» clipped).
- Words: every line confirmed by whisper medium, large-v3-turbo and large-v3; the final reel too (match 0.99).
- Lip sync: s2 s3 s5b PASS check_speech. s4b failed only on lag (+125 ms against a 120 limit; the line has no word starting with ب/م) and was passed on phone_sync.py
  (b of «الاستقبال» closed, offset -60 ms) and on the lip/voice plot. Final reel: audio +5 ms and picture +4..8 ms against the source clips.
  phone_sync on the last shot inside the finished mix read -100 ms (limit 90): the same shot alone reads -40, the music moves the letter timing.
- Voice: flow-native PASS, with a wider spread than before: pitch medians (Praat) 222 / 243 / 228 / 214 Hz, 13.5% lowest to highest, 6-10% between neighbouring shots. Trial 3 of 3 passed.
- BUG FOUND in build_reel.py: each shot was rounded up to the next 30 fps frame, so the picture fell behind the voice. Measured: booth-3-mistakes 25/83/92/142 ms late per shot, lantern about 33 ms. Fixed.
  booth-3-mistakes rebuilt as *_synced.mp4; the scheduled post (tonight 20:30, 470210737) was NOT changed.
- Reel 21.6 s, -13.3 LUFS. Metricool 470462844 (IG/TT/YT), 470462858 (story 12:35), 470462875 (LinkedIn). 12:30 because Dal episode 1 holds 19 Dec 20:30.
- Leftover credits: furniture-warehouse (20 Dec) frames for all 5 shots + clips s1 s2 s3, all pass. s4 and s5 still to make.

## 16 Dec 2026 13:15 (follow-up, shady.y.ksa credits) — idea 7 furniture-warehouse -> scheduled 20 Dec 20:30
- The dawn run had already scheduled logo-sculpture (19 Dec 12:30), so shady.y.ksa's 50 credits went to furniture-warehouse s4/s5 (frames W_f4/W_f5 from IndexedDB, new u/2 project 4824ca77).
- s4 take 1: words 1.0 (medium, large-v3, turbo) but phone_sync FAIL: the second m of «مؤتمرك» had open lips (closure came ~100 ms early, during the t). Speech also started late (1.25 s). Dropped.
- s4 take 2 (added "starts speaking immediately", "presses her lips together on every m and b"): words 1.0 on all three models, check_speech PASS (anchor), phone_sync PASS (all 4 b/m closed, offset -40 ms).
- s5: words 1.0 on all three models, check_speech PASS (corr 0.66 + anchor), phone_sync PASS (3/3 m closed, offset -80 ms). Voice starts at 0.05 s; «كلمنا» heard in full by large-v3 and turbo.
- Voice: flow-native. Pitch medians (Praat) s2 228 / s3 203 / s4 238 / s5 216 Hz (17% lowest to highest; neighbours 11 / 17 / 9%). Speaker similarity (resemblyzer): s3-s4 0.85, s4-s5 0.81, s2 is the outlier at 0.72-0.77 with the rest (s2 is from the dawn run). Wider than the 10% target; accepted, flag for the next reels.
- Reel 21.8 s, -13.2 LUFS. Final whisper (large-v3 + turbo): all 24 words in order. Frames looked at every cue; no text collisions (s4 English split into two cues to fit).
- Same-topic: nothing about furniture on 19-21 Dec; 20 Dec 20:30 had only a draft story. Metricool 470904733 (IG/TT/YT), 470904871 (story 20:35), read back: hashtags + AI flags OK.
- Raw main URLs gave 404 for a few minutes after the push (CDN); used the commit-SHA raw URLs for Metricool instead.
- Credits left on u/2: 8. Container had been reset: whisper large models, transformers and resemblyzer were reinstalled.

## 16 Dec, calendar rebuild (chat session)
- Shady asked for the whole schedule to be re-planned. All posts moved to the slots in calendar/CALENDAR.md; queue slots changed; reel time is now 18:00, story 18:30, LinkedIn 11:00. uuids are unchanged, Metricool ids changed.

## 16 Dec 2026 ~21:00 — cover crop incident + full audit of everything scheduled (Shady: "no more mistakes")
- Instagram and TikTok profile grids crop 9:16 covers to 3:4 (only y 240-1680 shows). Titles were cut on 4 published reels:
  booth-3-mistakes, floor plan («وين مخططك؟»), sculptures («مجسمك… من الفكرة للواقع»), brand film (bottom Arabic line). Fixed covers
  in covers_gridsafe/ and on Shady's PC (02_Output\Covers Grid Fix); published covers can only be swapped in the Instagram phone app.
- Scheduled: covers of 18 Dec (idea to opening) and 23 Dec (lantern) were cut too; replaced in Metricool (new ids 471570367, 471570395), read back byte-identical.
  All other 30 scheduled reel covers and all 11 Instagram feed posts checked with the crop drawn: OK.
- Audit of 188 scheduled items (17 Dec - 22 Feb): hashtags on all, no "|" on LinkedIn, no emojis, no "ورشة", phone numbers correct, AI flags consistent,
  every Instagram post/reel has its story at +30 min, winter/reindeer items are drafts only (will not publish).
- Same-topic: 20 Dec had two Ramadan posts and 21 Dec two sculpture posts. Swapped the LinkedIn posts of 20 and 21 Dec (new ids 471588777, 471588791).
- New rule + tools/cover_gridcheck.py in RUNBOOK and calendar/CALENDAR.md.

## 19 Dec 2026 04:11 (scheduled run) — idea 10 brief-checklist -> scheduled 24 Dec 18:00
- No LOG entries for 17/18 Dec Lama runs (calendar was rebuilt by chat sessions). Took the earliest todo by slot: brief-checklist (24 Dec). Look A.
- Same-topic: 23-25 Dec have Najdi facade, Dal episode, lantern reel, home furniture ideas, Founding Day LinkedIn, Ramadan restaurant, perfume store, and sketch-to-3d (booth) on 25 Dec.
  Kept the 24 Dec caption on event decor (search line «تصميم وتنفيذ ديكور الفعاليات في الرياض»), no booth words, so it does not repeat the 25 Dec booth subject. 24 Dec already has a LinkedIn post -> no LinkedIn.
- Frames (Nano Banana 3, u/1, free): hook desk, s2 tape measure, s3 colour-swatch booklet, s4 blank wall planner (first take too wide, face 14% -> redone tighter), s5 chest-up.
- Clips: s2 s3 s4 on arch (45 cr), hook x3 + s5 on info@ (48 cr). Hook take 1: the falling desk calendar had printed dates and a garbled month name -> dropped. Take 2: white card with a red dot looked like a flag -> dropped.
  Take 3: calendar lands face down, plain grey back, no text; three thuds at 0.75/1.85/2.75 s match the landings; no speech (whisper).
- Words: every line heard in full by whisper medium, large-v3-turbo and large-v3 (only شي -> شيء spelling). Final reel: all 19 words in order on turbo and large-v3.
- Lip sync: check_speech PASS on s4 (corr) and s5 (anchor). s2/s3 failed only on corr lag (+-167 ms, long silent tails make the median-gap anchor say OPEN at gap 0.002-0.008).
  phone_sync PASS on all four: offsets s2 -60, s3 -80, s4 -40, s5 -60 ms; every b/m closed. Pre-speech mouth movement trimmed: in-points s2 9/24, s3 10/24, s4 30/24 (silent 0.6-1.2 s mouth movement), s5 9/24.
  Final mix: audio +5 ms, picture about +8 ms against the source clips (all shots).
- Voice: flow-native PASS. Pitch medians (Praat, speech only) s2 242 / s3 257 / s4 233 / s5 215 Hz (neighbours 6 / 10 / 8%, lowest-highest 18%); speaker similarity (resemblyzer) 0.78-0.87.
- Reel 19.2 s, -13.3 LUFS, first frame not black, cues looked at, no text collisions. Cover --one-line (2-line title covered her forehead); grid check OK.
- Metricool 475376612 (IG/TT/YT 24 Dec 18:00; caption edited once, id changed from 475376266), story 475376331 (18:30). Read back: hashtags + AI flags OK; Metricool media byte-identical to the repo files.
- u/3 (sh.yasser): image generation FAILED with "We noticed some unusual activity ... browser extensions that modify the page" while flow_helper.js was installed. After a reload (no patches) it worked.
  Rule: install the interceptor only right before downloading, after all generations of that tab are submitted.
- Leftover credits -> sketch-to-3d (25 Dec) prepped: s2 + s5 on sh.yasser (24 cr), both pass (phone_sync -60 ms; pitch 229 / 230 Hz). Still to make: hook, s3, s4.
- Credits left: arch 5, info 2, shady.y.ksa 2 (refresh 13:03), sh.yasser 2 -> none >= 12.

## 20 Dec 2026 16:05 Riyadh (dawn run fired ~12 h late) — idea 12 sketch-to-3d, BLOCKED by sign-out
- Credits at start: arch 2 and info@ 2 (spent earlier today by another session), shady.y.ksa 50, sh.yasser 50.
- Frames (Nano Banana 3, u/2, free): hook sketch on desk (no text), s3 Lama beside a wall screen showing the K_f5 booth render, s4 Lama in the booth (first try full body, face too small -> redone mid-thigh up, face ~1/6).
- u/2: hook clip submitted (12 cr); within ~15 min u/2 dropped from 38 to 2 credits — another session is generating on u/2 at the same time.
- u/3: s3 + s4 clips (30 cr). s3 downloaded (SHA OK). s3 words 0.99 (whisper medium: تشوفها = Najdi -ah), check_speech fails only on corr lag +167 ms; phone_sync pending (torch/transformers reinstalling).
- ~16:30 the built-in browser was signed out of every Google account (Flow batchexecute 401, then redirect to /about; accounts.google.com shows no account). Cause unknown; no sign-out was clicked in this run. Passwords are never typed -> run stopped, retry scheduled in 3 h, Shady told.

## 20 Dec 2026 17:05 — sketch-to-3d finished after Shady signed the accounts back in -> scheduled 6 Jan 18:00
- The 16:30 sign-out was done by the PRODA Family Night session (its own note: "I accidentally signed out all accounts on 20 Dec ~16:20").
- Downloaded hook s1 (u/2) and s4 (u/3), no new credits. Hook: pencil sketch glows, lifts and becomes a solid scale model of the same booth; no text, no hands.
- Words: s3/s4 in full on large-v3-turbo (medium hears واللي as والذي). phone_sync PASS s3 -80 ms, s4 -60 ms (s2/s5 passed 19 Dec). s4 in-point 12/24 trims 0.5 s of silent mouth movement.
- Voice flow-native: pitch medians s2 230 / s3 232 / s4 241 / s5 231 Hz (5% spread, the tightest so far).
- Reel 19.9 s, -13.2 LUFS; long Arabic cues of s3 and s4 split in two so no line touches the edges; final whisper (large-v3 + turbo) all 22 words in order.
- Same-topic: 26 Dec 18:00 is Dal ep3 (a booth from an empty floor) -> moved to 6 Jan 18:00; ramadan-tent-corporate takes 25 Dec. Metricool 477033100 + story 477033121, read back, media byte-identical.
- Credits now: u/3 20, every other account 2 (hook reels batch and Dal used u/2, u/4, u/5 today). New shared plan: flow/PLAN.md + flow/LEDGER.md.
- 20 Dec 17:15 Shady: Lama keeps wearing the same outfit. True: brief-checklist and sketch-to-3d both used look A, and no approved look (B-G) has reached a reel yet. Fixed: a `look` per idea in queue.json (G Ramadan, F Founding Day, C factory, B interiors/design, D openings/sculptures, E conferences/exhibitions, A only for install-night), runbook rule "never the same look twice in a row". sketch-to-3d will be reshot in look B before 6 Jan.
- 20 Dec 17:15 Shady rejected the sketch-to-3d edit: cuts land on blinks and mid-motion, s4->s5 is a jump cut in the same booth, and «ونصنّعه لك» is mispronounced (Whisper still matched it). Both posts set to draft. New edit QA in RUNBOOK 3b (cut frames: eyes open + lips closed, 0.35 s hold, no jump cuts, tashkeel in prompts). Reshoot in look B planned.
- 20 Dec 20:15 leftover run: ramadan-tent-corporate (25 Dec) prepped in look G, all 5 start frames made and checked (free). No clip: sh.yasser had 5 credits instead of 20 (spent by a job that did not claim it in flow/LEDGER.md). Clips go to the 04:17 run on /u/0 and /u/3.

## 21 Dec 2026 04:22 (run A) — ramadan-tent-corporate (25 Dec, look G) IN PROGRESS, nothing scheduled
- Credits: only u/3 had any (50). u/0 did NOT refresh overnight (below 12 at 04:25), u/2, u/4, u/5 also below 12, u/1 left to Family Night (its 04:00 project was open, ledger line not marked done).
- Frames (free): f4b (new angle, colleagues on the left, fixes the f2/f4 twin), f3b (face 1/6 instead of 1/9), hook_lit (same photo with the tent lights on, for Start/End frames).
- s2 PASS after removing 5 silent frames of mouth opening (frames 7, 9, 11, 13, 15 of 24 fps, audio cut by the same 5/24 s inside silence): voice lead 0.5 -> 0.3 s, phone_sync -60 ms before and after. s5 PASS. s3 take 1 rejected (starts on frame 1, flat 200 Hz voice).
- Words on s2, s3, s5: all heard by medium, large-v3-turbo and large-v3 (medium writes وظيافة: same sound in Najdi).
- Pitch s2 239 / s5 209 Hz, speaker similarity 0.77.
- Prompt that worked (s2): Single continuous unbroken shot, no scene cuts. Locked-off static camera on a tripod: framing stays exactly as in the start frame. Photorealistic, 24fps natural motion blur. Keep the woman, her outfit and the setting exactly as in the start frame. The brass lanterns glow steadily and the tent fabric moves very slightly. Her arms stay relaxed at her sides. She looks into the camera and right away, in a warm, confident adult female voice with a natural Saudi Najdi accent and a calm medium pace, says every word clearly: "<line with tashkeel>" She says the line only once, then closes her lips and holds a gentle closed-lip smile with open eyes, looking at the camera, until the end. Crisp isolated foreground dialogue with a very quiet night ambience, no background music. Clean pure cinema frame with zero text, no subtitles, no captions, no logos.
- MISTAKE: a blind click on a context menu hit "Download" on LOOK_G.jpg (uploaded images have a shorter menu and it had moved) -> a Save dialog probably opened on Shady's PC. Runbook rule added.
- ramadan-photo-spot (27 Dec): all 5 look G frames made and checked (free), status prepped.

## 21 Dec 2026 14:55 (run B, fired 1.5 h late) — ramadan-tent-corporate: hook + s4 pass, s3 fails on voice again, NOT scheduled
- Credits: u/2 50 -> 8 (s3 15, s4 15, hook 12). u/0, u/1, u/3 below 12. u/4 and u/5 full but claimed by the hook-reel job (PC was offline at 12:05 and 13:07; its retry is at 20:05), so left alone.
- s1 PASS. s4 PASS after removing 5 silent frames (8, 9, 11, 13, 15; audio cut by the same 5/24 s inside silence): kept frame 7 so the lips open gradually. phone_sync -60 -> -80 ms, b closed.
- s3 take 2: words on 3 models and sync perfect (lag 0, phone_sync -60), but 201 Hz flat again. Similarity (resemblyzer): take 1 vs take 2 0.95; s3 vs s2 0.69, vs s4 0.75, vs s5 0.70. The list line pulls the voice flat, so the prompt must fight it.
- s3 prompt for take 3: same as s2, but replace the voice part with: "She stands still with closed lips for half a second, looking into the camera, then in a bright, warm, fairly high-pitched adult female voice with a natural Saudi Najdi accent, lively and inviting, her intonation rising on each item of the list and falling on the last one, at a calm medium pace, says every word clearly: «جَلْسات، فَوانيس، سِجّاد، وضِيافَة»".
- Test cut built with the rejected s3 as a placeholder: every other cut has open eyes and closed lips, no text collision, cover grid OK, look G. Hook text «وش ناقص شركتك في رمضان؟».
- Setup notes: resemblyzer needs torch.load weights_only=False with the current torch; pip also needs praat-parselmouth.
- 21 Dec 21:45 retry: no account had 15 credits, nothing generated. Tent slot is now 3 Jan (factory reels took 25 Dec); the finishing note in queue.json is corrected to match.

## 22 Dec 2026 15:11 (run B, fired 2 h late) — ramadan-tent-corporate -> scheduled 3 Jan 18:00; ramadan-photo-spot all 5 shots made (prepped)
- Run A (04:17) left no log, ledger line or Flow project today; treated as not run, so /u/0, /u/1 and /u/3 still had their credits.
- Tent s3 (the only missing shot): 5 more takes. /u/2 x2 with "fairly high-pitched": 210-212 Hz and speaker similarity to s2/s4 only 0.61-0.64 (a different voice) -> rejected. /u/0 x2 with the s2 voice wording: 203 Hz (sim 0.61) and 208 Hz (sim 0.76) -> rejected for pitch. /u/0 take 5e ("warm, confident, youthful ... cheerful and welcoming as if inviting guests inside"): 221 Hz, sim 0.74-0.76 -> PASS.
  Lesson: never ask Flow for a "high-pitched" voice (it swaps the speaker); describe the mood (cheerful, welcoming) instead.
- s3 = take 5e with silent mouth-opening frames 8-16 removed (video and audio by the same 9/24 s, kept frame 7 so the lips open gradually). Words in full on large-v3-turbo and large-v3 (medium writes وظيافة: Najdi ض). phone_sync -40 ms (no b/m in the line). Cut at 4.40 s: lips closed from 3.88 s, blink at 4.50 s.
- Voice flow-native. Pitch s2 241 / s3 221 / s4 239 / s5 209 Hz (neighbours 8 / 8 / 12.6%; s4-s5 was judged at the limit on 21 Dec, no credits left for a new s5). Speaker similarity across shots 0.74-0.80.
- Considered putting s4 before s3 (smoother pitch) but s2 and s4 are the same tent interior: that would be a jump cut. Kept the script order.
- Reel 23.3 s, -13.6 LUFS, first frame not black. Eyes open and lips closed at every cut (measured). Strip every 0.25 s looked at. Final whisper on both large models: all words in order. Endcard re-rendered (endcard.mp4 is gitignored): «غبقة شركتك علينا» / Your company ghabga, set up by us.
- Same-topic 2-4 Jan: 2 Jan crescent (LinkedIn) + match nights + Dal foam; 3 Jan lantern journey; 4 Jan NRF booths. No tent or ghabga post. 3 Jan already has a LinkedIn post -> no LinkedIn.
- Metricool 480385591 (IG REEL + TikTok + YT Short, 3 Jan 18:00) and story 480385849 (18:30). Read back: hashtags, isAiGenerated / isAigc / isAiGeneratedContent all true; Metricool media byte-identical to the repo files.
- ramadan-photo-spot (7 Jan, look G): s2r, s3, s5 take 1 pass; s4 take 1 passes words and phone_sync but is 215 Hz with similarity 0.70-0.73 (retake advised); s5 take 2 rejected (large-v3 hears نصمم ونركب without -ah); two hook takes (B has the flash click at 1.0 s). Details in queue.json.
- Interceptor: the Flow submit button shows "Not enough credits" right after a successful submit (it seems to fire twice); the job still runs. Check the tiles, not the warning.
- preview_start reused the first tab; use tabs_create + navigate for each account.
- Credits left: /u/0, /u/1, /u/2 about 5, /u/3 about 11. /u/4, /u/5 untouched (hook-reel job).
- 22 Dec 21:40 Shady REJECTED the tent cut: «شركتك» pronounced wrong (say_check: Lama said sharkatak, -81.5, vs sharikatak -93.2; Whisper had accepted it), Lama stands still the whole reel, every frame is her face and the tent is only background. Reel 481029262 and story 481029296 set to DRAFT (still on 3 Jan). New standing rules: RUNBOOK 0b (TV-ad direction: product first, varied shot sizes, Lama moves, camera moves, voice over b-roll) and 0c (tashkeel + tools/lama/say_check.py). New plan_v2 for the tent in queue.json (status reshoot). New file lama/DIRECTING.md; an ad-study scheduled task adds lessons to it every 2 days.

## 23 Dec 2026 04:22 (run A) — ramadan-tent-corporate RESHOT in TV-ad style -> scheduled 3 Jan 18:00
- Gap check (Metricool 23 Dec - 4 Jan, 3-day ranges): every day has a reel or a YT Short except 31 Dec (reserved for the booth teardown film), 3 Jan (tent reel was DRAFT) and 4 Jan (no reel or Short; ramadan-restaurant-facade slot). Took the tent reshoot first (nearest gap day).
- Look G (Ramadan). DIRECTING technique used: cut on the word (each list item gets its own insert) + J/L cuts (voice starts over the hook; s5 line continues over the warehouse).
- Credits at start: /u/0 50, /u/1 50, /u/3 50 (all three refreshed). Spent: /u/1 36 (3 inserts), /u/0 48 (coffee, wide x2, warehouse), /u/3 45 (walk-in x3). Left: /u/0 2, /u/1 14, /u/3 5.
- Frames (Nano Banana 3, free, /u/3): T3_walk0/T3_walk1 (+closed-lip version), T3_majlis, T3_lantern, T3_carpet, T3_coffee, T3_wide, T3_stock, saved in IndexedDB lama_frames. Several image jobs failed once ("failed to generate", not charged) and worked on Retry.
- Walk-in s2: take A said «شركتك» as sharkatak again (say_check sharkatak -77.6 vs sharikatak -88.8) even with "sha-ri-ka-tak" in the prompt -> line changed to «خيمة رمضان داخل مقرّكم» (simpler, RUNBOOK 3b). Take B: words right, lips in sync, but mouth open 0.4 s before the voice and voice similarity to s3 only 0.64. Take C (start frame regenerated with closed lips): words right on 3 models, phone_sync -60 ms, sim 0.70, 244 Hz -> used, cut in on the closed lips of the m with the first syllable heard over the hook.
- Note on say_check: the aligner favours shorter strings (about 4 points per letter), so compare variants of the same length or look for a large margin; the sharkatak margin (11) was far beyond that.
- Wide iftar take 1: Lama walks onto the floor spread among the dishes (culturally wrong) -> rejected; take 2 keeps her on the carpet behind the table.
- NEW DOWNLOAD METHOD (faster, 3x fewer chunks): b-roll is re-encoded in the page with WebCodecs (seek every frame of the Flow blob at 24 fps, H.264 5 Mb/s Annex-B, optional frame range) and rebuilt with ffmpeg -r 24; dialogue audio comes as 48 kHz PCM from decodeAudioData (same start as ffmpeg: no AAC priming trim in either; Flow video has an elst that only removes the B-frame delay). Helpers in tools/lama/flow_helper2.js (_dl2, _sheet, _tc, _aud, _k/_ka). One javascript result is capped at ~262 K characters and one browser_batch at ~500 K, so pull 2 chunks per batch. Never install helpers before a generation in that tab: /u/0 failed with "unusual activity ... extensions that modify the page" after _drop was injected; reload first.
- Flow settings (mode, length) are shared across tabs/accounts in this browser: set them again before each generation.
- Reel 21.4 s, -13.5 LUFS. Metricool 481617217 (reel, was 481029262) + story 481617236 (was 481029296), draft false, read back OK.
- Leftovers: /u/1 12 cr -> ramadan-restaurant-facade (4 Jan) hook take A (plain facade -> Ramadan decor lit), status prepped. All accounts now below 12 (/u/0 2, /u/1 2, /u/3 5; /u/2 untouched, refreshes 13:03).
- Saved to PC: 02_Output\PRODA Lama Daily\ramadan-tent-corporate\PRODA_Lama_ramadan-tent-corporate_v2.mp4 + _cover_v2.jpg.
- 23 Dec 12:50 Shady replied «مقركم وليس مقريكم»: s2 says maqarrikum. Cause: I wrote a kasra under the rr (MSA genitive) in the prompt; Flow read it as written. Whisper turbo had written مقريكم and say_check leaned to the i variant (-72.5 vs -74.4) but I accepted it - wrong call: when any check hears an extra vowel, regenerate. Reel 482050875 + story 482050891 back to DRAFT; tent idea status reshoot (only s2 to redo, details in queue.json). Lesson: write tashkeel for the spoken Saudi form, never MSA case endings.

## 23 Dec 2026 13:25 (run B) — ramadan-tent-corporate s2 fixed (maqarrkum) -> scheduled 3 Jan 18:00 again
- Only s2 redone, on /u/2 (refreshed 13:03), 15 credits, one take. Start = the closed-lip frame from /u/3 project cffdeb33 (copied to IndexedDB as T3_walk1c, dropped on /u/2 project cbd7eec8). Prompt = take C prompt read from Flow, line copied from queue.json «خَيْمَة رَمَضان، داخِل مَقَرّكُم» (line_check OK, checked letter by letter in the prompt box) + one sentence asking for maqarrkum with no i sound.
- Take D PASS: large-v3 and turbo both write مقركم; say_check maqarrkum best (-65.8), maqarikum -67.8, maqarrikum -75.3 (take C leaned to the i form); phone_sync on 2x face crop 4/4 m closed, -80 ms; pitch 231 Hz, similarity 0.74-0.78 (old take 0.69-0.74). check_speech fails only on corr (+83 ms full frame vs -167 ms crop: face 1/8 of frame) -> phone_sync decides (RUNBOOK 3).
- Cut: in 16/24 on the closed lips of the m, len 88/30, J-cut 5/24. Pre-speech mouth movement (0.12-0.58 s) and a blink (0.21-0.33 s) are cut. Reel v3 21.3 s, -14.0 LUFS; all 18 words in order on both large models; strip every 0.25 s looked at; endcard re-rendered (gitignored).
- Metricool: reel 482112616 + story 482112654, draft false, read back (hashtags, isAiGenerated/isAigc/isAiGeneratedContent true, media byte-identical). Saved to 02_Output\PRODA Lama Daily\ramadan-tent-corporate\ (v3 mp4 + cover).
- Lesson kept: the prompt tashkeel decides the vowels; no case vowel before an attached pronoun.
- 23 Dec 14:10 run B leftovers (/u/2, 30 credits; /u/2 now 5): ramadan-restaurant-facade (4 Jan, look G) re-planned as a TV-ad cut (plan_v2 in queue.json; DIRECTING technique: cut on the word + people using the space + L-cut ending). All 4 lines pass line_check; romanized lines written before generating. Frames free on /u/2. s2 walk-in PASS (words on 2 large models + say_check la/an, phone_sync -60 ms); gold shop lettering appears at the right edge after 3.0 s -> zoom 1.10 toward the left in the edit. s5 close: words and sync pass, but say_check leans jahhaz/jaahiz on «جهّز» -> kept as candidate, not passed (details and a simpler retake line in queue.json). Status stays prepped.
- Gap check 24 Dec - 4 Jan (Metricool, 3-day ranges): every day has a reel or a YT Short except 31 Dec (reserved: booth teardown film) and 4 Jan (ramadan-restaurant-facade slot, 2 of 5 Lama shots now made). The 30 Dec tent posts (IG/LinkedIn/TikTok/Short) are 4 days before the 3 Jan tent reel, outside the same-topic window.
- /u/0, /u/1, /u/3 were at 2-5 credits this morning (they refresh overnight); /u/4 and /u/5 left alone (hook-reel job's accounts, no ledger line saying they are free).

## 24 Dec 2026 04:22 (run A) — ramadan-restaurant-facade finished in TV-ad style -> scheduled 4 Jan 18:00
- Gap check (Metricool 24 Dec - 5 Jan, 3-day ranges): every day has a reel or a YT Short except 31 Dec (reserved: booth teardown film) and 4 Jan (this idea's slot). Took ramadan-restaurant-facade (prepped, gap day).
- Look G (Ramadan). DIRECTING technique: cut on the word (one detail insert per list item) + J-cuts (s2 voice starts over the hook, s5 "khall" over the suhoor wide) + people using the space (suhoor seating in use).
- Shot sizes: wide hook -> medium walk -> detail arch -> close lantern -> medium warm-light tilt -> wide suhoor -> close Lama. Hook text (curiosity, true to the footage): «ليش الناس وقفت هنا؟».
- Credits at start: /u/0 50, /u/1 50, /u/3 50. Spent: /u/0 45 (s3 voice x2, s4 voice; one s3 attempt on R04_closeb was BLOCKED "may include a prominent person", refunded -> use R04_closea), /u/1 48 (3 inserts + hook retake), /u/3 42 (s5 retake, suhoor wide, sketch-to-3d s2). Images free.
- Hook take B: Start = new unlit frame (decor installed, lights off, made free from R04_hook_lit), End = R04_hook_lit: LED roof line, then lanterns, then arch backlight switch on; passers-by stop and look. Replaces take A (decor faded in).
- s3 voice (VO over inserts): both large models hear every word; full-line aligner: dialect daafya wins. Pitch (Praat) s2 234 / s3 210 (retake 214, same) / s4 248 / s5 251 Hz. s3->s4 is 18% (over the 12% guide) but speaker similarity s3-s4/s5 0.82-0.86 = same voice; the list line is simply read lower. Kept take 1; noted here.
- s4 voice: words on both models; jalsat beats jalasat by 8 on the full-line aligner; tshidd clear.
- s5 retake with the simpler line «خَلّ مَطْعَمَك جاهِز قَبْل عِشْرِين يَنايِر» (cause changed, RUNBOOK 0d.6): large-v3 + turbo hear خل مطعمك جاهز قبل 20 يناير (1.00); check_speech PASS (bilabial anchors), phone_sync PASS -60 ms (m, m, b closed). Aligner leans jahhaz/jaahaz by 2-3 points but in the same clip ashreen beats ishreen by 4.1 and yanaayar beats yanaayir by 3.3 (known a-bias), so no wrong vowel. Silent mouth opening 0.25-0.79 s -> cut in at 1.00 s on the closed lips of the m, "khall" heard 0.25 s over the suhoor shot.
- Suhoor wide: from 2.7 s the waiter's shirt back shows a small printed mark -> only 0-2.5 s used.
- Cuts: eyes open and lips closed at every Lama cut (s2 in frame 25 after a blink at 22-23, looked at); holds 0.62 s (s2) and 0.42 s (s5).
- Reel 19.3 s, -14.0 LUFS; all 23 words in order on large-v3 and turbo; strip every 0.25 s and full frames at every cue looked at; no text collisions; s2 zoom hides the shop lettering.
- Same-topic 3-5 Jan: 3 Jan lantern-journey post + tent reel, 4 Jan NRF booths, 5 Jan booking-deadline post. No other restaurant-facade post (the 25 Dec restaurant post is 10 days away). Lanterns appear only as one list item here. 4 Jan already has LinkedIn -> none.
- Metricool 483533484 (IG REEL + TikTok + YT Short, 4 Jan 18:00, cover set) + story 483533501 (18:30). Read back: hashtags, isAiGenerated / isAigc / isAiGeneratedContent true; Metricool media byte-identical to the repo files.
- Saved to PC: 02_Output\PRODA Lama Daily\ramadan-restaurant-facade\ (mp4 + cover).
- Download note: on /u/0 one _dl2 timed out but the blob arrived later and was still caught by the interceptor (no Save dialog); check _caught before retrying.
- Leftovers 05:30 (/u/3, 15 cr): sketch-to-3d (6 Jan, reshoot in look B) got plan_v2 (TV-ad) and its s2 take in look B (b_s2_take1.mp4, PASS: words on both large models, phone_sync -60 ms, 228 Hz, similarity 0.94). Frame K_B_f2 saved in IndexedDB. All accounts now below 12 credits (/u/0 ~5, /u/1 ~2, /u/3 ~8; /u/2 5, refreshes 13:03; /u/4 /u/5 belong to the hook job).

## 24 Dec 2026 13:21 (run B) — sketch-to-3d look-B reshoot (6 Jan): 3 of 4 new clips pass, s5 needs a retake; PC went offline
- Gap check (Metricool 25 Dec - 8 Jan, 3-day ranges): every day has a reel or a YT Short except 31 Dec (reserved: booth teardown film) and 6 Jan (sketch-to-3d posts 477042561/477042571 are DRAFT until this reshoot passes). Took sketch-to-3d (reshoot, gap day). Same-topic 5-7 Jan: no other booth post (4 Jan NRF and 8 Jan Dal ep3 LinkedIn are 2 days away).
- Look B. DIRECTING technique: same object twice (Peugeot: sketch -> render on a screen -> the real booth with visitors) + cut on the word (render insert on «tshoofah») + J-cut (line 3a over the real booth wide, cut to Lama on the closed lips of the m of «tasmeem»).
- Shot sizes: detail hook (sketch -> model) -> medium close Lama at the drafting table -> insert hand + monitor -> close render -> wide real booth with visitors (tracking) -> medium Lama in the booth -> endcard.
- /u/2 (50 at 13:03): s5 7 s (21), s3 voice 5 s (15), s4 wide 4 s (12) = 48. Frames free (8 new, in IndexedDB lama_frames, names in queue.json).
- s3 voice PASS (words on large-v3 + turbo, phone_sync -40 ms, 225 Hz, sim 0.87). s4 wide OK by eye.
- s5 take 1: words on both large models, phone_sync PASS -60 ms, aligner prefers walli over walladhi by 20+ points (check_speech's smaller model writes MSA والذي), no weak word; «ونصنّعه» formants and aligner pattern match the old take, so the aligner cannot prove it is better than the 20 Dec one. Pitch 260 Hz vs 225-227 Hz (+15%) -> retake on /u/4 (no hook-job claim or activity there today; it refreshes before the next hook run). Cut plan if it had passed: in 70/24 (lips closed on the m, eyes open), hold 0.73 s, blinks only inside the shot.
- /u/4 /u/5: the hook job left no ledger line today and /u/4 shows no generation since 21 Dec; /u/4 has >= 42 credits (settings panel, no warning at 42).
- Edit prepared: make_b.py + endcard (title «من الرسمة… للواقع»). Inserts are slow push-ins on the stills K_B_ins1 and K_B_render1 (no credits).
- 13:40 the built-in browser became unreachable (Shady's PC offline). Retried once, then scheduled a retry in 3 h. Idea stays in_progress; nothing scheduled.
- 16:46 retry 1: PC still offline (bridge unreachable twice). Retry 2 set for 20:10 (after Flow's ~17:00-20:00 free-generation block; 3 h would have landed inside it).
- 20:10 retry 2: PC back. Copied the stills K_B_ins1 / K_B_render1 into the repo (SHA checked). s5 take 2 on /u/4 (calm, low, no gesture): 228 Hz but large-v3 heard «ونصنع لك», turbo «ونصنعلك» (ending -ah dropped) -> rejected. Take 3 (same + a sentence asking for the full -ah before «لك», cause changed per 0d.6): both large models hear every word with «ونصنعه» on its own (0.97), phone_sync PASS -60 ms, 246 Hz (+9% vs s2/s3, inside 12%), similarity 0.79. Take 1 (260 Hz) not used.
- Cut: hook -> s2 desk (in 24/24) -> screen insert (VO «nhawwilha tasmeem thulaathi al-ab3aad») -> render insert cut on «tshoofah» -> real booth wide with visitors, line 3a starts over it -> Lama in the booth, cut in at 41/24 on the closed lips of the m of «tasmeem», eyes open; hold 0.63 s after «lak». Pitch s2 227 / s3 225 / s5 246 Hz.
- Reel v2 20.97 s, -13.6 LUFS; all 22 words in order on large-v3 and turbo; strip every 0.25 s and the cue frames looked at; background booths in the wide carry no legible text. Cover title above her hair, inside the grid crop.
- Metricool: reel 484537289 + story 484537310 (the old DRAFT posts, media replaced), 6 Jan 18:00 / 18:30, draft false; read back: AI flags on IG, TikTok, YouTube, hashtags present, media byte-identical. Saved to PC 02_Output\PRODA Lama Daily\sketch-to-3d\ (v2 mp4 + cover).
- Credits: /u/2 ~2, /u/4 ~8. /u/5 untouched today (no hook-job activity seen): run A at 04:17 can spend it before its ~11:57 refresh.

## 25 Dec 2026 13:17 (run B, fired 14:44) — ramadan-photo-spot finished in TV-ad style -> scheduled 7 Jan 18:00
- No run A log today (no commits from it); /u/0 and /u/1 still had their overnight credits. PC online.
- Gap check (Metricool 25 Dec - 5 Jan, 3-day ranges): every day has an IG reel and a YT Short. No gap day; took the prepped idea (ramadan-photo-spot, 7 Jan) per RUNBOOK 0.
- Look G. Followed director_notes (techniques: IKEA small hand action -> wide on the click (shutter detail -> hook wide), Golden Chicken person beat -> product close-up, cut on the word for the list line, J-cut line 1 over the hook, L-cut line 4 off Lama over the product). DIRECTING.md technique copied: Sciex frame spec per shot (sizes/lens written into every frame prompt).
- Shot sizes: detail shutter -> wide hook -> close family -> detail phone photo -> medium-wide Lama walking (tracking) -> close lantern -> wide atrium (للمول) -> medium restaurant corner (المطعم) -> close shop crescent (أو المحل) -> medium close Lama on camera -> medium arch lights switching on at night -> wide hook bookend -> endcard.
- Change to the plan (hard rule): the night install crew shot became the arch's lights switching on in the empty mall at night. Both crew frames (logo given as a reference image) printed garbled "PRCDA/PRZDA" on the black vests (RUNBOOK 0 workers rule). Also «قبل رمضان» ends over the light-up, not over the bookend.
- Voice: s2r (line 1) and s3_take1 (line 2) reused as VO. Line 3 retaken: s4_take2 (/u/0, cafe frame P27_f4): large-v3 + turbo hear للمول المطعم أو المحل; phone_sync PASS -80 ms (4 m closed); check_speech PASS (anchors); 225 Hz. say_check lilmol vs lilmal leans to a by 3 (the known a-bias, same on s4_take1). Speaker similarity 0.68-0.75 (list line read lower, like the restaurant list line on 24 Dec); s4_take3 from the arch frame gave the same (0.64-0.74, 226 Hz), so the list line is simply read lower; kept take 2.
- Line 4: s5_take1 REJECTED today: large-v3 heard نصمم ونركب (no -ah) although turbo heard the endings (0d.5). Retake with tashkeel «نْصَمِّمَه وِنْرَكِّبَه قَبْل رَمَضان» + a sentence asking for the full "ah" ending (cause changed, 0d.6): s5_take3 (/u/2, frame P27_f5): both large models hear نصممه ونركبه قبل رمضان; phone_sync PASS -80 ms (3 m + 2 b + 1 m closed); check_speech words ok once a 0.5 s lead-in is added (VAD dropped the first word because speech starts at frame 0), corr lag +167 ms but no word-initial ب/م, so phone_sync decides (RUNBOOK 3); 220 Hz, similarity 0.81 to s3, 0.75 to s4. Mouth sheet looked at: closures on every m/b, closed smile from 2.9 s.
- Cuts: s5 face from frame 0 (lips closed, eyes open) to frame 34 (closure of the b of winrakkibah, lips closed, eyes open), then L-cut. Line cuts on the word from phone_sync letter times: i3laan 4.33, bihawiyyat 7.93, al-mat3am 10.77, aw 11.80.
- Reel 22.6 s, -12.9 LUFS; all 22 words in order on large-v3 and turbo (turbo writes ونركبها = Najdi -ah); strip every 0.25 s and the cue frames looked at; no text collisions; hook text «ليش الكل يتصوّر هنا؟». Cover title one line above her head, inside the grid crop.
- Same-topic 6-8 Jan: 6 Jan booth reel + Europe nights; 7 Jan general Ramadan decor reel 10:00 + Dal ep5 LinkedIn; 8 Jan kiosk + Dal ep3 LinkedIn. No other photo-spot post. 7 Jan has LinkedIn -> none.
- Metricool: reel 485489285 (IG REEL + TikTok + YT Short, 7 Jan 18:00, cover set) + story 485489455 (18:30). Read back: draft false, hashtags, isAiGenerated / isAigc / isAiGeneratedContent true; Metricool media byte-identical to the repo files. Time 18:00 from RUNBOOK 7 / CALENDAR (the task prompt says 20:30; the runbook wins).
- Credits spent: /u/0 39, /u/2 42, /u/1 15 (backup s5 take, project 9dc6d55a, not downloaded). Images free.
- Leftovers 15:40-16:20 -> proda-architects (1 Jan, look B) status prepped: hook (bare room -> finished office, /u/1), line 1 walk-in (words OK, face too small for lip sync: VO only or retake), line 2 factory track (PASS), line 3 VO (PASS), line 4 showroom (phone_sync PASS; large-v3 spells برودة: say_check first). Details in queue.json. All accounts below 12 credits; /u/4 and /u/5 left to their own jobs (teardown film claims them on 26 Dec).
- Same-topic and gap check for 1 Jan not redone this run (next run does it before scheduling proda-architects).

## 25 Dec 2026 16:45 (same session, Shady replied «ممتاز كمل وجدول وانشر انت مدير») — proda-architects edited and scheduled 1 Jan 18:00
- Look B. DIRECTING techniques: IKEA small hand action -> wide (switch click -> room transformation hook), cut on the word for both list lines, Golden Chicken person/product alternation (never two Lama shots in a row), L/J cuts.
- Shot sizes: detail switch -> wide room bare -> finished (light sweep) -> close handle (تشطيبات) -> close CNC (ديكور) -> detail sanding hands (وأثاث) -> medium Lama factory track (بأنفسنا) -> wide office in use (للمكاتب) -> medium showroom with visitors (المعارض الدائمة) -> close shop counter (والمحلات) -> wide finished room (brand name VO) -> medium close Lama in the showroom (نفس الجودة + hold) -> endcard.
- Changes to the director plan: line 1 walk-in take is voice over only (face too small for lip sync during the dolly), so Lama is on camera twice, not three times; the trowel insert failed in Flow and was dropped; the bookend comes before Lama's last line because line 4 only has a clean cut-in point in the pause before «nafs» (the start has a blink on the b).
- QA: both large models hear all 17 words in order (large-v3: نصنعها = Najdi -ah; برودا أركيتكتس); phone_sync PASS on lines 2-4 (-60/-60/-80 ms); line 4 say_check brooda beats barooda by 8.7; pitch 256/234/245/230 Hz (line 1 VO +9%), similarity 0.73-0.90. Cut frames looked at (lips closed, eyes open). Reel 20.7 s, -13.5 LUFS; strip every 0.25 s looked at, no text collisions.
- Same-topic 31 Dec - 2 Jan: no fit-out/interiors post (1 Jan: crescent reel 10:00, Europe nights LinkedIn doc, factory reel 11 wall-art colours 21:00 - a different subject). 1 Jan has LinkedIn -> none.
- Metricool reel 485551115 + story 485551125; read back (hashtags, AI flags on IG/TikTok/YouTube), media byte-identical. Saved to PC 02_Output\PRODA Lama Daily\proda-architects\.

## 25 Dec 2026 21:50 (same session) — Shady: «ليه كل اللقطات صور… كنت اتمنى يكون فيه حركات»; wedding reel; group brand video
- Cause told to Shady: the director_notes budget made the inserts free stills with slow push-ins. New RUNBOOK 0e: every insert is a real Flow clip with motion. proda-architects (1 Jan) and ramadan-photo-spot (7 Jan) set to status `reshoot` (inserts only, same Lama takes, then updateScheduledPost) = first job of the next runs.
- New idea n=22 proda-weddings-empty-hall (look D, slot 23 Jan 18:00, the first free evening in CALENDAR). Facts only from weddings.proda-sa.com (read 25 Dec in the built-in browser): no numbers. 4 lines passed line_check. director_notes = 7 motion inserts + 4 Lama lines.
- Group brand video (PRODA = parent; PRODA Events, PRODA Weddings «برودا للأفراح» as on its site, PRODA Art): 28 s 9:16, HyperFrames, source in brand/proda-group/. VO ElevenLabs Noura (rW7uwwRaxyvZHzBOTZYF, eleven_v4), take A of 2, atempo 1.07; both large whisper models hear every word. Footage: shots of lama/brandfilm_9x16 cut on its real shot boundaries (scene detect), weddings-site photos, project photos without client names. No client names on screen. Not scheduled: sent to Shady for OK first (it names two sub-brands that have no site yet), and asked whether PRODA Architects joins as a fourth.
- 23:00 v2 of the group video with PRODA Architects as the fourth company (Shady asked). New VO (take B; take A said «ومصمع»), architects scene = the 1 Jan reel's bare-room -> office transformation clip + 3 photos from architects.proda-sa.com. 32.5 s. Still waiting for Shady's OK and a date before scheduling.
- 23:20 ad study (scheduled task): 5 lessons added to DIRECTING.md (Ministry of Tourism A Living History, King Salman Park Founding Day, stc Founding Day sound, Hornbach Just A Board, Mercedes Art of Craftsmanship). director_notes written for n=9 founding-horse (11 Jan): living horse freezes into the gold sculpture (hook), same horse in every shot, foam -> carved -> gold stages, museum orbit shot. title_fix: the 3 m in title_ar is not an allowed fact, keep it off cover and caption until Shady confirms.
- 26 Dec: Shady confirmed the 3-m horse sculpture («ياعم اكد»); added to RUNBOOK allowed facts, title_fix hold removed from n=9.
- 26 Dec 03:20 v3 of the group video after Shady's notes (no explanation, straight into the companies; pointing-men shot removed; Lama and Dal added). 17.5 s. Waiting for OK + date.

## 26 Dec 2026 04:21 (run A) — RESHOOT of proda-architects (1 Jan) + ramadan-photo-spot (7 Jan) with real motion inserts; ramadan-crescent-entrance (8 Jan) prepped
- Gap check (Metricool 26 Dec - 9 Jan, 3-day ranges): every day has an IG reel + YT Short except 8 Jan (no reel, no Short = the slot of ramadan-crescent-entrance). Drafts seen (not ours): 29 Dec 21:00 + 21:30, 31 Dec 10:30, 4 Jan 10:30, 7 Jan 10:30.
- Order of work per RUNBOOK 0e: the two `reshoot` ideas first (1 Jan first), then leftovers on the gap-day idea (crescent, 8 Jan).
- proda-architects: 7 inserts as 3 s Omni Flash clips from the same stills (switch click, palm on walnut -> handle grip, CNC cutting with chips, sanding strokes, office dolly-in with people working, showroom couple walking/touching a bag, hand on stone counter). In-points chosen on clean frames (handle 0.5 s, CNC 1.2 s, office 0.8 s, showroom 0.6 s; switch ends on the click at 0.93 s). make.py timings unchanged; audio corr 1.0 with the approved cut; -13.5 LUFS; strip every 0.25 s + insert frames looked at. Both large models: all 17 words in order (large-v3 writes المعارضة الدايمة for المعارض الدائمة; same audio as the approved 25 Dec cut, turbo writes المعارض).
- ramadan-photo-spot: 6 inserts as clips (thumb on shutter ending on the white flash, phone turned + swipe, lantern turning with light patterns + family, atrium crane-down with shoppers, couple selfie in the restaurant arch, girl opening her arms at the crescent). Audio corr 1.0; -12.9 LUFS; all 19 words in order on large-v3 + turbo (turbo: ونركبها = Najdi -ah). Insert frames looked at, no readable text.
- Metricool (updateScheduledPost, full original content): proda-architects reel -> id 486243510 (1 Jan 18:00), ramadan-photo-spot reel -> id 486243692 (7 Jan 18:00). Read back: hashtags, isAiGenerated / isAigc / isAiGeneratedContent true, cover kept; Metricool media byte-identical (sha) to the v2 files. Stories unchanged. Both ideas back to `scheduled`.
- Endcards re-rendered with HyperFrames from each idea's endcard/ (endcard.mp4 is not in git).
- Crescent (look G), DIRECTING techniques used: IKEA small action -> wide (hook lights up section by section), Peugeot "prove any size" planned for the factory inserts. Lama takes: line 2 PASS; line 1 and line 4 rejected (turbo hears يشوف without -ah / prothetic a in انركبه وانفكه) with the cause change written in queue.json; hook + hotel insert OK. Details in queue.json.
- Flow notes: picker search box (type the file name) is the reliable way to put an uploaded still in Start; context-menu clicks are often ignored the first time; the composer resets (refs and text lost) whenever a tile finishes, so add refs right before submitting; a find() ref for "Add to prompt" can point at the wrong place: click by screenshot. /u/0 image generation failed twice with "unusual activity" right after a reload (video worked), so frames were made on /u/5 and moved via IndexedDB.
- Credits: /u/1 45 (5 left), /u/3 54 incl. one refunded failure (about 5 left), /u/0 39 (about 2 left), /u/5 42 + 12 refunded failure (about 8 left). All accounts below 12. /u/2 and /u/4 not touched (run B / hook job).
- 26 Dec 13:30 (same session, Shady live): «اول لقطة فيه غلط المفتاح بيتحرك في اتجاه معاكس… اعمله بيركب لوحة تحكم سمارت هوم». proda-architects v3: first insert = gloved hand mounting a modern black-glass smart-home panel that lights up (m_smart.mp4, /u/2 9 credits; /u/2 image generation hit "usage limit", frame made on /u/1). Metricool post 486583377 (1 Jan 18:00) media replaced, read back byte-identical. Ramadan photo-spot reel: Shady «ممتاز».
