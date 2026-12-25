# PRODA group film (25 Dec 2026)
Shady asked: «فيديو نوضح ان برودا هي الشركة الأم وتحتها برودا ايفينتس وبرودا ويدينجس وبرودا ارت… خفيف سريع مع vo».
- v2 (25 Dec 23:00, Shady: «حط برودا اركيتيكتس كمان»): four companies, 32.5 s, 1080x1920, -14.7 LUFS. Render: `npx --yes hyperframes@0.10.27 render --output out.mp4` after `python3 gen.py`; audio muxed with ffmpeg (VO take B atempo 1.1 at +0.25 s, music ducked under the voice, PRODA_Andalus_02_Reels_30s at -10.5 dB, whooshes on the gold wipes, low hit on the end card).
- VO: ElevenLabs Noura rW7uwwRaxyvZHzBOTZYF, eleven_v4, take B (vo_noura_4co_takeB.mp3; take A rejected: both models heard «ومصمع»). Script in gen.py captions.
- Footage: shots of lama/brandfilm_9x16.mp4 cut on its own shot boundaries; photos from weddings.proda-sa.com and the proda-sa.com project gallery (no client names shown).
- Status: draft sent to Shady 25 Dec; not scheduled until he approves (Architects added in v2; Arabic on screen «برودا آركيتكتس» as in the 1 Jan reel; its site says «برودا معماريون»).
- QA note: on the full 32 s file whisper writes the last «برودا» as «برويدا» because it falls on the 30 s window edge; the same audio cut 14-32.5 s, and the raw VO, read «برودا» on both models.
