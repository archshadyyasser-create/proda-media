# Lama daily reel — runbook

One reel per Flow credit refresh (~03:50 Riyadh). Shady asked for this to run end to end on its own:
generate in Google Flow, edit, voice, schedule on all platforms. He will not click anything.
Reply to him in Egyptian Arabic. No emojis in posts.

## 0. Start
- Clone: `git clone https://github.com/archshadyyasser-create/proda-media && cd proda-media` (push with `git -c push.negotiate=true push origin main`).
- Pick the first idea in `lama/auto/queue.json` with status `todo` (or `in_progress` from a failed run, resume it).
  Set it `in_progress`, commit. If fewer than 5 `todo` ideas remain, write 10 new ones in the same format
  (edit `make_queue.py`, rerun) — new angles: exhibitions, sculptures, Ramadan (deadline 20 Jan), Founding Day
  (15 Ramadan, deadline 31 Jan), furniture rental (~4,000 pieces), PRODA Architects interiors, tips/FAQ.
  After 20 Jan drop Ramadan booking angles; after 31 Jan drop Founding Day booking angles.
- Hard rules: no Christmas / Santa / nutcracker / winter-celebration imagery; never "ورشة/workshop" (always مصنع/factory);
  no real client names or logos; no invented numbers (allowed facts: factory in Riyadh, ~4,000 furniture pieces,
  fastest booth 24 h build + 9 h install, a 7-m chair for a mall opening); Lama is a digital host — never present her as a real employee.

## 1. Start frames (images)
- Lama refs: `lama/ref/lama_face.png`, `lama/ref/lama_full.png` (long dark wavy hair, no hijab, open black abaya-style
  long coat over a cream top and cream trousers). Keep her identical in every frame.
- Make one 9:16 start frame per shot in Flow (Nano Banana image, uses the refs as ingredients) on account u/1 or u/2.
  Check the credit counter before and after the first image; if images cost credits, make the frames in Gemini or ChatGPT instead.
- Photoreal, real light, slightly imperfect; no text, no logos, no signs. The hook shot (shot 1) has no Lama.
- Look at every frame (Read the image) before using it; redo any with a wrong face/outfit, extra fingers, text, or a Christmas look.

## 2. Video in Flow
- Domain is now https://flow.google.com (old labs.google redirects). Accounts in the built-in browser:
  `/u/1/` arch.shady.yasser@gmail.com and `/u/2/` shady.y.ksa@gmail.com work. `/u/0/` info@proda-sa.com and
  `/u/3/` sh.yasser@proda-sa.com currently ask "Verify it's you" (password) — skip them; never type a password.
  If they work again, use them too.
- Free plan: 50 credits/day per account. Omni Flash 720p = 3 credits/s (4 s = 12, 5 s = 15, 6 s = 18).
  A reel is ~23 s = ~69 credits; keep the rest for 1–2 retakes. Flow blocks free generations ~17:00–20:00 Riyadh.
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
- DOWNLOAD (no Save dialog — never use the Download menu, it pops a dialog on Shady's PC):
  open the clip's edit view (`/u/N/project/<project>/edit/<workflowId>` — click the tile), then
  `read_network_requests` urlPattern `as29s` → read the last one's body by requestId → take the
  `https://flow-content.google/video/<id>?Expires=…&KeyName=…&Signature=…` URL (unescape `\u003d`→`=`, `\u0026`→`&`)
  → `curl -o shots/sN.mp4 "<url>"` in the cloud workspace. Verified working 15 Dec 2026.

## 3. QA per shot (redo while credits remain)
- Contact sheet of 4 frames per shot; check face/outfit consistency, hands, no text/subtitles, no camera push/warp.
- `faster-whisper` (medium, ar) on each dialogue shot: every word of `line_ar` must be heard. Note where speech starts/ends.

## 4. Voice
- Cut the dialogue of all sync shots onto one track aligned to the edit (same in/len as the spec), export dialog_native.wav.
- ElevenLabs voice changer: model `eleven_multilingual_sts_v2`, voice Noura `rW7uwwRaxyvZHzBOTZYF` (Lama's voice),
  one take only. Check the ElevenLabs balance first (account_get_usage); if under 2,000 credits, skip the voice changer
  and keep Flow's native voice.
- `python3 tools/lama/sibfix.py lama dialog_native.wav dialog_sts.wav dialog_fix.wav` then use dialog_fix.wav.
- Whisper the final track again.

## 5. Edit
- Endcard: copy `tools/lama/endcard/`, set the Arabic slogan to the idea's `title_ar` if it fits one line, else keep
  "مجسمك… من الفكرة للواقع"-style short line; English line + "0594440909 · proda-sa.com". Render with the
  hyperframes skill (`plugin-cli.mjs render`), 1080x1920, 4.4 s.
- Write `spec.json` (see header of `tools/lama/build_reel.py`): shot in-points trimmed to the speech, subtitles a/b from
  whisper, Arabic = line_ar, English = sub_en; hook shot mode `sfx`, `loud_shot` = 0.
- `python3 tools/lama/build_reel.py spec.json PRODA_Lama_<slug>.mp4`
- Check: frames at every cue (no text collisions; subimg.py asserts), loudness ≈ -14 LUFS, whisper the final file,
  no black first frame.
- Cover + story: `python3 tools/lama/covers.py <clean frame of a Lama shot, without subtitles> "<title_ar>" "<title_en>" cover.jpg story.jpg`.
  Look at both.

## 6. Save and host
- Push `lama/auto/out/<slug>/` (mp4, cover, story) to the repo; check each raw URL returns 200.
- Save mp4 + cover to Shady's PC: `C:\Users\shady\Videos\PRODA Studio\02_Output\PRODA Lama Daily\<slug>\` (device_commit_files).

## 7. Schedule (Metricool, blogId 8132934, Asia/Riyadh)
- Publish date: 2 days after the run, 20:30. If that day already has a feed reel at 20:30, use the next free day.
- Post A: providers instagram + tiktok + youtube. instagramData {type REEL, isAiGenerated true}, tiktokData {title, isAigc true,
  privacyOption PUBLIC_TO_EVERYONE}, youtubeData {type short, title "<title_ar> | برودا #shorts", madeForKids false,
  isAiGeneratedContent true, category HOWTO_STYLE}, videoThumbnailUrl = cover. Caption: Saudi dialect 2–3 lines +
  one short English line + "واتساب 0594440909" + 5–8 hashtags (Arabic + English, always include #برودا #PRODA).
- Post B: instagram STORY at 20:35, media = story.jpg, no text, isAiGenerated true.
- Post C (Mon/Wed/Sat only): linkedin, same time, فصحى + English, hashtags, and NEVER the character "|" (it cuts the
  post on LinkedIn); linkedinData {type post, previewIncluded true}.
- Read back the created posts (getScheduledPosts) and confirm hashtags + AI flags are there.

## 8. Close
- Mark the idea `scheduled` with the dates and Metricool ids in queue.json, append a line to `lama/auto/LOG.md`, push.
- SendUserMessage to Shady (Egyptian Arabic, 3–4 lines): the reel name, when it goes up, and attach the mp4 with SendUserFile.
- If something blocked the run (credits, sign-in, offline PC), say so in one line and schedule a retry with send_later
  in 3 hours (max 2 retries per day), keeping the idea `in_progress`.
