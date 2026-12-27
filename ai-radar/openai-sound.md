# OpenAI Sound (ChatGPT Plus) for PRODA sound effects — how-to

Launched 23-24 Dec 2026 in ChatGPT (web and desktop) and Codex, for every paid plan from Go up, so it is inside Shady's Plus.
Makes stereo sound effects, ambience, instrumental music and narration. No singing, no lyrics, no voice cloning,
no audio upload. Every clip carries an inaudible SynthID watermark. Uses the normal Plus allowance; no API yet.

Use it for sounds that do not come with a Flow clip: HyperFrames films (group video, Dal episodes, brand film),
endcards, the PRODA sonic logo, or a Flow insert whose native sound is weak. Lama dialogue stays Flow native.

1. Built-in browser -> chatgpt.com (Shady's Plus account). Switch the composer to **Work** (top toggle). Sound does not run
   in Instant/Light: open the model menu -> Power -> Medium or higher.
2. Ask for ONE sound per request, 2-6 s, with the words "Generate a sound file with your sound generation tool", the action,
   the material and the mic distance, and "no music, no speech". Example: "a large laser-cut steel crescent set down on a steel
   workbench, heavy soft clunk and a short ring, close mic, 3 s".
   Do not ask for a multi-part timeline in one file: on 27 Dec ChatGPT spliced two takes itself and left 0.7 s of digital
   silence (6.8-7.5 s) and a hard cut at 7.9 s. We assemble the timeline ourselves in make.py / HyperFrames.
3. Getting the file without a download on Shady's PC: in the page, hook window.fetch (record URLs that contain "estuary"),
   click the Download button of the mp3, then fetch that URL inside the page, base64 it and read it with javascript_tool
   (large results land in a file), rebuild with python. Note: the click itself may also save a copy in Shady's Downloads.
4. QA: spectrogram (ffmpeg showspectrumpic) for gaps and clicks, onset time of the hit, loudness. Normalise to the reel mix.

## Test 27 Dec 2026 (factory sound bed, 12 s)
- Delivered WAV + MP3, 48 kHz stereo, true peak -3.5 dBFS, -27.6 LUFS, made in about 2 minutes.
- Laser + sparks (3-7 s): broadband crackle, wide stereo (L/R corr 0.54): good. Metal clunk: onset at 7.525 s for a 7.5 s cue: good.
  Factory hall tone (8-12 s): steady low rumble, fades at the end: good.
- CNC router (0-3 s): came out as regular clicks (~10 per second) with no steady spindle whine: weak, regenerate as its own clip.
- Verdict: usable source of free SFX layers if made one sound at a time. Replaces ElevenLabs sound effects
  (eleven_text_to_sound_v2 is removed by ElevenLabs on 1 Mar 2027 anyway).
