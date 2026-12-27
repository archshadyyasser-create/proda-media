# AI radar log (weekly, for PRODA)

One line per item: date | item | tested? | verdict. Later runs: do not re-report an item already here unless it changed.
Rules: never buy, subscribe or start a paid trial; never sign up to a new service without Shady's OK; Flow video credits not before 12:00 Riyadh.

## 2026-12-20 (first run, covers 13-20 Dec; Flow items from 5-8 Dec added because this is the first run)
- ElevenLabs decision | tested on 5 real reels (LOG 15-19 Dec) | flow-native voice passed 5/5 -> Lama no longer needs ElevenLabs. Creator period ends 5 Jan 2027 21:01 UTC, 19,879 credits left on 20 Dec. Told Shady it can be cancelled; offered to cancel (needs his yes). RUNBOOK section 4 now makes flow-native the default.
- Lyria 4 in Flow Music (Google, 15 Dec) | not tested: flowmusic.app needs a first "Continue with Google" sign-up, asked Shady | free plan with daily credits and unlimited downloads (flowmusic.app home page, read 20 Dec); edit one section/stem/lyric without regenerating; songs 45 s-5 min, 48 kHz; SynthID watermark; Arabic lyrics not confirmed. Verdict: best free source for reel music and the oud sonic signature; replaces ElevenLabs music. How-to: ai-radar/flow-music-lyria4.md.
- Flow Tools: SVG Editor, Blueprint Editor (room photo -> floor plan), Image Extract layers (Google, 8 Dec) | checked in the built-in browser on u/1: banner "Layers and SVGs in Flow Tools - Upgrade" | paid (AI Pro/Ultra) only; not proposed. Free route for CNC vectors stays: local potrace/vtracer.
- Flow agent, 60 s multi-shot film from one chat (Google, 15 Dec) | not available | AI Ultra early access only; wider rollout early 2027. Re-check then.
- Veo 3.1 Fast/Quality and Omni 1.1 retired from Flow (5 Dec) | n/a | pipeline already on Omni 1.2 Flash (3 cr/s, clips 3-15 s). No change.
- Gemini Helium (Google, 18 Dec) in Gemini app and Workspace (Docs, Sheets, Slides) | not tested | rolls out over 15+ days to eligible Workspace plans; check if proda-sa.com Workspace gets it.
- Gemini Live 1 GA, 70+ languages (16 Dec); Gemini Transcribe 1 (10 Dec) | not tested | API, needs a key; no PRODA gain over whisper today.
- GPT-Live-1.2 in ChatGPT (OpenAI, 18 Dec) | not tested | live camera/screen sharing in voice on Plus (phone apps); 15 new voices incl. Egyptian Arabic, no Saudi voice -> not for Lama. Useful for Shady on site: show the camera, talk through a snag.
- ChatGPT: Chat+Work merged, file creation in chat (14 Dec); dot emails suppliers and compares quotes (Plus, mid-Dec) | not tested | supplier RFQ comparison could help procurement; keep RFQ rule (no exact specs).
- Claude Sheets out of beta, all plans (17 Dec); Claude Design inside Claude (14 Dec) | not tested | already paid; Excel quotations stay on the arabic-excel skill (client needs .xlsx).
- ElevenLabs Dubbing v2.5 (15 Dec), Lipsync (17 Dec), Apps in ElevenCreative (18 Dec) | not tested | not needed by PRODA; does not change the cancel decision.
- Seed3D 3.0 (ByteDance, 14 Dec): 1-6 views -> 3D, part-level editing, up to 4K geometry, 8K PBR | not tested | only in China's Jimeng app, no global free access. Watch: strongest new base-mesh source for foam/fiberglass sculptures.
- Image-to-3D state (Dec): Hunyuan3D 3.6, Tripo v3.1 (top blind vote Nov), Meshy 7.1, Rodin Gen 2.5, TRELLIS.2 (MIT, needs 24 GB GPU) | not tested this week | nothing new released 13-20 Dec outside Seed3D.
- Seedance 2.6 (ByteDance, 16 Dec) | n/a | API "to follow", paid. Skip.
- DeepSeek V4.1-Flash-1214 open weights (14 Dec); Grok 4.8 announced for next week (18 Dec) | n/a | no PRODA use.
- Meta WhatsApp Business API: general-purpose AI assistants banned, business-scoped bots allowed (reported from 14 Dec; date disputed, Meta terms since Jan 2026) | n/a | any PRODA WhatsApp bot must answer only about PRODA (quotes, site visits, rentals), hand over to a person, and its vendor must not train on the chats.
- last30days engine run (topic: 3D/rendering/video/Arabic TTS, 7 days) | ran | only 2 Hacker News items; Reddit and YouTube unreachable from the sandbox. Web search carried this week.

## 2026-12-20 evening: ElevenLabs comparison (Shady: "cancel it if not needed, but compare well")
- What ElevenLabs did this period (flows 15-19 Dec; 111,121 of 131,000 credits used): Dal's voice (eleven_v4, voice Noura, emotion tags, 19 Dec), family-film narration by Lama (v4, 16 Dec), brand/tech VO (15 Dec), music (eleven_music_v2_5: Andalusian oud 70 s for the family film 17 Dec, Middle East track 19 Dec). Lama reels: not since 15 Dec.
- Free replacements: Lama on-camera dialogue = Flow native (passed 5/5). Standalone voice (Dal, narration) = Gemini TTS in AI Studio: not tested, first use needs accepting the Gemini API terms + a free API key, and free-tier prompts may be used for training. Music = Lyria 4 in Flow Music: not tested, sign-in with Google was blocked pending Shady's explicit OK.
- Verdict: do NOT cancel yet. Run the two A/B tests (same Dal line, same family narration, same oud brief; ElevenLabs references saved from flows DLhS1fINTbIMalLSbD8N, nYGUzyIV5J0mS89oK0Ug, iiGsb54Kimzvy8aYwd4j) once Shady OKs the two sign-ups; decide before 5 Jan 2027.

## 2026-12-20 night: A/B done (Shady approved both sign-ups)
- AI Studio (arch, u/1): Gemini API terms accepted, marketing emails off. Speech playground, model gemini-3.8-flash-tts, voice Nika + style text ("young Saudi woman from Riyadh, Najdi..."): generation is FREE in the playground (3 runs, no key or billing). Voice Design (custom voice) needs a paid key -> not used.
  Get the audio without a download: hook HTMLMediaElement src (data:audio/wav), re-encode in page to webm/opus with MediaRecorder, pull base64 (large results save to file).
- Lama narration (first 5 lines of the family film): words all right on whisper turbo for both. Gemini pitch range 16.1 st vs ElevenLabs 12.4 st (livelier), median 203 vs 238 Hz.
- Dal line: ElevenLabs exact. Gemini added a fifth «وهذا» and said «هاي» for «هيييه» -> needs retakes + whisper check per line.
- Music, same 70 s oud brief: Lyria 4 (Flow Music free, profile GardenAtom38 on arch) followed the arc better (RMS -21 -> -15 -> -21 dB, quiet start and soft end); ElevenLabs flatter (-18 -> -14 -> -19). Both about -14 LUFS. Free plan: daily top-up credits, mp3/wav/m4a + stem downloads, ~5 credits a song. Clip URL media.flowmusic.app/clips/<id>.m4a downloads straight from the container.
- Verdict: free stack covers all three jobs (Flow native for Lama on camera, Gemini TTS for standalone voice with a whisper check, Lyria 4 for music). Sent Shady the 6 A/B files; cancel ElevenLabs Creator before 5 Jan unless his ear rejects the Gemini voice.
- 20 Dec, Shady's ear: Gemini Lama narration "much more real" than ElevenLabs; Gemini Dal take 1 (cartoon style) "too childish"; both oud tracks good.
  Dal retake with an adult playful style (Nika, median 225 Hz vs 294 Hz before): take 3 words exact on large-v3 and turbo (4x «وهذا»); brand word heard as «بريدا». Sent as 2C. How-to: ai-radar/gemini-tts.md.
- 20 Dec: Shady: 2C says «بريدا», wrong. Fix found: text «بروودا» + pronunciation line in the style. Short test and full Dal line both heard «برودة» (vowel right) on large-v3 and turbo, words exact, median 235 Hz. Sent as 2D. gemini-tts.md updated.

## 2026-12-27 (covers 20-27 Dec)
- ElevenLabs decision | checked account 27 Dec: Creator active, 113,310 of 131,000 used (17,690 left), resets/renews 5 Jan 2027 21:01 UTC | 2,189 credits used since 20 Dec on the group brand video VO (Noura, 23 Dec) although Gemini TTS had won the 20 Dec A/B. No cancel answer from Shady yet. RUNBOOK section 4 now names a free source for every job (Flow native, Gemini TTS, Lyria 4 / own oud tracks, OpenAI Sound) and keeps ElevenLabs only if Shady asks by name. Re-offered the cancellation (needs his yes, before 5 Jan).
- OpenAI Sound in ChatGPT and Codex (OpenAI, 23-24 Dec) | TESTED on Plus (shadyyasser91, Work mode, GPT-6.2 Sol Medium): 12 s factory sound bed for the crescent/factory reels | included in Plus; SFX, ambience, instrumental music, narration; no singing, no voice cloning, no upload; SynthID. Laser sparks, metal clunk (onset 7.525 s for a 7.5 s cue) and hall tone good; CNC router came out as clicks, and ChatGPT's own splice left 0.7 s digital silence. Verdict: free SFX source, one sound per request, we assemble. How-to: ai-radar/openai-sound.md. Side effect: clearing the composer removed a stale Tallah image-prompt draft from ChatGPT's new-chat box (text kept in this session); the download click may have saved Factory_Reel_Foley files in Shady's Downloads.
- Claude 3D Builds + Opus 5.6 / Sonnet 5.6 (Anthropic, 21 Dec) | not tested: the automated browser may not type on claude.ai | 3D Builds beta on Pro/Max/Ultra (Shady = Ultra, Opus 5.6 is his default): text/photo/sketch/CAD -> editable 3D, components, stress tests, export to CAD/slicers (formats not published). Plan limits doubled until 3 Jan 2027 16:00 PT. Verdict: worth using for counters, furniture and Dal statue frames before factory-cutlist. How-to + prompt: ai-radar/claude-3d-builds.md; offered to set up.
- ElevenLabs changelog 21 Dec: Lipsync API, Dubbing v2.5 default, Voice Design v4, music_v1 removed 31 Jan 2027, eleven_text_to_sound_v2 removed 1 Mar 2027 | n/a | nothing PRODA needs; strengthens cancel.
- Flow Music / Lyria 4 | re-checked (Hokai, 24 Dec): free plan still $0 with daily top-up credits; no price change | no action.
- Mistral Voxtral Mini TTS 3.1 (21 Dec, public preview, 39 languages, cloning, ~$13 per 1M chars) | not tested | Arabic not confirmed, paid API -> skip.
- OpenAI GPT-Ada / Voyager program (21 Dec), GPT-6.2 Cyber (21 Dec) | n/a | invite-only.
- Grok 4.8: Musk (24 Dec) promised a beta "shortly after Christmas" | n/a | not out yet; re-check.
- Seedance 2.6 Flash (ByteDance, 18 or 22 Dec), Meta Muse Network (21 Dec), Kimi K3.2 Flash, Tencent Hy4.1 Flash, DeepSeek derivatives | n/a | no PRODA use.
- 3D: no new image-to-3D release this week (Meshy 7.5 out 27 Nov, Tripo H3.5 preview, Hunyuan3D 3.6 cloud only). SDForcer (TRELLIS.2-based, ComfyUI core 24 Dec) needs a 24 GB NVIDIA card | not tested.
- SketchUp AI / 3ds Max: nothing new this week (SketchUp AI Dec 2025, Autodesk Assistant Mar 2026).
- Google: nothing new for Gemini/Flow/Veo/Nano Banana/Lyria 19-27 Dec (Helium 18 Dec already logged; Helium now in AI Mode for AI Pro/Ultra, 21 Dec). Google Business Profile: age-restricted businesses need a storefront (not PRODA).
- Saudi/Gulf: HUMAIN's "full stack by 15 Dec" claim (Nov) not confirmed as delivered; HUMAIN+ moved to Q1 2027 | n/a.
- last30days engine | not run: fresh container needs its first-run setup, and last run reached only Hacker News | web search carried this week.
