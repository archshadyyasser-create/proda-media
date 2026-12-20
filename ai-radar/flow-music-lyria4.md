# Flow Music (Lyria 4) for PRODA music — how-to

Why: free plan with daily credits and unlimited downloads (flowmusic.app, read 20 Dec 2026). Lyria 4 (15 Dec 2026) makes
45 s to 5 min tracks at 48 kHz and edits one section, stem or lyric without regenerating the song. It can replace ElevenLabs
music for reels, Dal episodes and the PRODA oud sonic signature, so ElevenLabs Creator can be cancelled.

Setup (once, needs Shady's OK because it creates a Flow Music profile):
1. Built-in browser -> https://www.flowmusic.app -> Get started -> Continue with Google -> arch.shady.yasser (u/1), the account
   already used for Flow images. No payment details; stay on the Free plan.
2. Never type a password; if Google asks to verify, stop and tell Shady.

Use:
- Prompt in English, instrumental only unless a song is wanted: e.g. "Instrumental, Andalusian oud lead with soft qanun and
  frame drum, warm and modern, 92 BPM, calm under a female voiceover, no vocals, clean ending at 30 s".
- For the sonic signature: ask for a 3-4 s oud motif, then use section edit to refine only the last note.
- Download WAV, put it in tools/lama/music/ with a clear name, normalise with ffmpeg loudnorm, and keep -14 LUFS on the final reel.
- No Christmas or winter-celebration styles.
- Every track carries Google's SynthID watermark (inaudible). Arabic lyrics are not confirmed yet; keep tracks instrumental.

Test plan for the first run after setup: one 30 s calm oud bed; compare by ear-proxy with PRODA_Andalus_03_Calm_VO_Full
(loudness, spectral balance, no artefacts at the loop point) and listen for a clean ending.
