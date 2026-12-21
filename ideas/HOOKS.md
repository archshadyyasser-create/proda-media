# STOPPED 21 Dec 2026: Shady said the AI-made hook reels feel too fake; idea dropped. Do not generate hook reels in Flow. He may send real ready videos to cut hooks from instead.

# Hook playbook for PRODA reels (research 20 Dec 2026)

Shady (20 Dec): make new, stronger hooks after studying the newest and strongest ones, and copy what works.

## What the data says (December 2026)
- Hook type hit rates, TikTok, week of 14-19 Dec 2026 (Virlo, 1.99M TikToks; share reaching its virality score 18+):
  curiosity / mystery 41.6%, trend reference 39.9%, cliffhanger 39.4%, POV setup 38.2%, comparison 36.3%,
  shock statement 35.9%, relatable scenario 34.4%, before and after 30.2%, plain question 29.2% (lowest).
  Source: https://virlo.ai/trending-on-tiktok-this-week
- So: stop writing the on-screen hook as a plain question ("وش ...؟"). Write it as a mystery statement, a POV line,
  a cliffhanger ("استنّ لين ...") or a reference to a known trend. Batch 1 (20 Dec) used questions; batch 2 tests the others.
- About 40-47% of viewers leave in the first 3 seconds (secondary sources: Social Media Examiner via Terra Market Group;
  ClipSpeed). A visual that starts mid-action at frame 0 beats a text-only opener (VidMob 2025 report, as quoted by
  Green Frog Labs: "incomplete visual" hooks 2.4x the 3-second retention of text-overlay hooks; not checked at source).
- Business accounts, 19 Dec 2026 (TryVolume, 519 posts at 2x+ usual reach): "pin the offer to a seasonal moment" 8x usual,
  "coin a named concept" 10x, "side-by-side bad vs good" 4x. https://tryvolume.app/working/business-and-marketing
- Process content (making something from scratch) is the top format for manufacturing (Videotto, secondary).

## Visual formats to copy (adapted for PRODA, made in Flow)
1. The crate / "Fell Off the Truck" reveal: a box falls or opens and the reveal is inside (trend: over 2M plays in a day, 4 Dec 2026, getstarrd roundup). PRODA: crate in the factory yard opens to a giant laser-cut lantern.
2. Giant hand from above / tiny world: a hand places a tiny object in a model, the camera dives in and it is real (circulating Nov 2026, fiddl.art roundup). PRODA: scale model of a mall, then the full-size sculpture.
3. Whip-pan reveal ("Plane Lady", Kapwing "Whip Pan to Face" template): odd moment, fast whip, payoff. Batch 1 used it.
4. Satisfying process, cliffhanger text: hot-wire foam cutting, last foam piece falls to reveal the shape. "استنّ لين يطيح آخر لوح."
5. "What is bro filming" curiosity caption over a strange action (the reel Shady sent, 870K likes). Batch 1 used the idea.
6. Seasonal pin: tie the hook to Ramadan or Founding Day deadlines (8x for business accounts).

## Rules that stay
- Every worker in a generated shot wears a black work vest with the PRODA logo (Shady, 20 Dec). Add the logo image
  (hooks/2026-12/proda_logo_ref.png) as an ingredient and check every frame.
- Reveal by 4 s, total 6-8 s, loops cleanly. Text sits above the Instagram caption area (y < 1560 on 1080x1920).
- Measure: Metricool 3-second view rate and average watch time of each hook reel against batch 1, 7 days after posting.

## QA that blocks scheduling (Shady, 20 Dec 2026, after batch 2 was pulled)
Batch 2 failed: the crate was slammed to the ground, the vest logo was wrong ("PRODA" plus a stray gold D, "PD"), and the lantern grew by itself between shots. Never schedule a clip with any of these:
- Physics: objects are handled the way a real crew would (no dropping, slamming or throwing PRODA products; panels are unbolted and lowered). Check the action frame by frame at 0.2 s.
- Scale and continuity: the hero object keeps the same size, shape and position from its first frame to the last. Compare the first and last frames side by side with a ruler line; any growth or redesign fails.
- Logo: wherever the vest logo is readable it must read exactly PRODA with the gold D, nothing added. Otherwise regenerate. Method: make the start frame as a still first (Flow image, free), check the logo letter by letter and the object scale, then Frames mode (Start = that frame, End = a checked frame of the same object at the same size) so the video cannot redraw them.
- If any doubt remains, regenerate or drop the shot. A flaw is never "flagged and scheduled".

## Sound and variety (Shady, 20 Dec 2026: "why the same music on every reel, and it clashes with the clips' own sound")
- No shared stock music bed. Each reel keeps the sound Flow generated for it (truck, footsteps, mall hush), levelled with dynaudnorm + loudnorm -14 LUFS, -1.5 TP.
- If a reel needs music, ask for it inside that clip's Flow prompt so it is born matching the picture, and never reuse the same track on two reels.
- Listen to every reel end to end before scheduling: no clash between music and on-screen action, no sudden loud jump at the reveal.
- Vary every new reel: different hook mechanism, location, camera move, time of day, colour mood and sound world from the last three reels. Never two reels in a row with the same structure.

## Lessons 21 Dec (what worked in Flow)
- Logo: put PRODA LARGE ACROSS THE BACK of the vest and shoot from behind the workers. Chest logos came out with a white D; back logos held the gold D in every frame of the video.
- Frames mode with an approved Start and End image kept the crate and lantern size steady. Describe the action as one simple forward motion ("hinged panel swings open like a door and never closes again"); a two-man lift made the panel close again mid-shot.
- Foam hot-wire reveal without people fails: Omni bulges the carving out of the flat block and throws the slabs. Next try needs a worker (back logo) lifting the last offcut away by hand, or a real factory clip.
