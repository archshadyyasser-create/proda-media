# Gemini TTS (AI Studio) for standalone PRODA voice — how-to

Shady, 20 Dec 2026: Gemini's Lama narration is "much more real" than ElevenLabs. Use it for any voice that is not spoken
on camera inside a Flow clip (film narration, Dal, story voice-overs). Free in the AI Studio playground on arch (u/1).

1. Built-in browser -> https://aistudio.google.com/u/1/generate-speech -> Create new dialog.
2. Model gemini-3.8-flash-tts. Speaker voice: **Nika** (open voice settings -> Commercial Voiceover -> Nika). Same voice for Lama and Dal.
3. Style (Style button: click the box and TYPE it, then Enter; form_input alone does not stick):
   - Lama: "Young Saudi woman from Riyadh speaking natural Najdi Saudi Arabic dialect, warm and smiling, confident, medium natural pace, real human documentary narration, not robotic"
   - Dal: "Adult young Saudi woman from Riyadh, natural Najdi Saudi Arabic dialect, her normal adult speaking voice, not a child and not a cartoon voice. Playful and teasing like talking to a friend ..." (Shady: a cartoon/child style is rejected)
   - ALWAYS add to the style: "Pronunciation: the company name is said BROO-DAA, with a long clear OO vowel like the English word brood plus aa. Never say breeda or brada."
4. Write the brand as «بروودا» (double و) in the text, never «برودا»: plain spelling came out «بريدا/براد» (Shady: wrong). Text into the speech block (form_input on "Speech block text"), Run. Custom Voice Design needs a paid key: do not use.
5. Getting the file without a download on Shady's PC: hook HTMLMediaElement `src` (data:audio/wav), play/pause once, re-encode in page
   with MediaRecorder to webm/opus 64 kb/s, read base64 with javascript_tool (large results land in a file), rebuild with python.
   See ai-radar/LOG.md 20 Dec for the snippet. Pressing Run twice without a change can replay the old take: change the text or reload.
6. QA every line: whisper large-v3 AND large-v3-turbo; turbo once miscounted a repeated word. Gemini sometimes adds or drops a
   repeated word and says "هاي" for "هيييه": retake until large-v3 matches the script. Loudness normalise to -16 LUFS before mixing.
