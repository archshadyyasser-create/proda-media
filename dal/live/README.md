# Dal live face (prototype, 21 Dec 2026)

`index.html` is Dal's face for the statue's TV: the eyes follow the nearest visitor, he greets when someone arrives, smiles when they come close, looks around when nobody is there and falls asleep after 20 seconds alone.

Status: internal prototype made by the daily ideas run. Not shown to anyone outside PRODA until Shady approves. The USB loop stays the plan for the statue; this is an add-on.

## Try it
1. Any laptop with Chrome or Edge, a webcam (USB or the laptop's own) and an HDMI cable to the TV. Put the camera on the statue, near the face, looking at the visitors.
2. Open `index.html`, press «تشغيل الكاميرا», allow the camera, press F for full screen. D shows the numbers. The second button tries it with the mouse, no camera.
3. The first start needs internet (about 17 MB: the detector and its model). For a venue without internet, save those files next to the page first (not done yet).
4. Distances: `NEAR` and `FAR` at the top of the script decide when he smiles. Tune them on the real TV.

## Tested 21 Dec 2026
Only in a headless browser with a made-up camera video: visitor on the picture's left, eyes went right on the screen (0.73); on the right, eyes went left (-0.72); close up, happy face; empty, looks around. Not tested yet on a real camera, the 55-inch TV, in factory light or with a crowd.

## Privacy (check before any client venue)
- Nothing is saved, sent or used to identify anyone. The detector looks for the outline of a person, not a face.
- Saudi rules on cameras in public places may still apply (signs, approval for image analysis). The only source read on the camera law is a vendor blog (waqi.ai, 30 Nov 2026), so get the venue's written approval and proper advice first.
- Where a camera is not wanted, use a motion or distance sensor with no camera: same face, simpler tracking.
