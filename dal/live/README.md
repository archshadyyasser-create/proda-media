# Dal live face (approved by Shady 21 Dec 2026)

Dal's face for the statue's 55-inch TV. His eyes follow the nearest visitor, he greets when someone arrives, smiles when they come close, looks around when nobody is there and falls asleep after 20 seconds alone. No sound yet. The USB loop stays as the backup.

- `PRODA_Dal_Live.html`: the page to use. One file, works without internet.
- `Start_Dal.bat`: Windows shortcut, opens it full screen and starts the camera by itself.
- `index.html` + `build.py`: the source. Detector: MediaPipe 0.10.21 and EfficientDet-Lite0 (Google, Apache 2.0), packed into the page.

## Setting it up on the statue
1. Laptop next to or inside the statue, HDMI to the TV, TV set as the only screen. TV picture mode "PC" or "Just scan" so the edges are not cut. Laptop on power, sleep off.
2. USB camera on the statue facing the visitors, at the middle of the face, as close to the screen as possible. If it is off to one side the eyes will look slightly wrong.
3. Put the two files in one folder and double-click `Start_Dal.bat`.
4. Press G: a gold frame shows where the program thinks the face opening is. Arrows move it, + and - change the width, [ and ] the height, until it sits exactly on the real opening. Press G again. It is remembered on that laptop.
5. Walk left and right, then come close. He should smile at about 1.2 m. To change that distance edit `NEAR` and `FAR` in `index.html` and rebuild.
6. D shows the numbers, F full screen, R resets the frame, Alt+F4 closes.

## Tested 21 Dec 2026, in a simulated browser only
Made-up camera videos, network off: one person left, right, close and gone; one person walking across; two people (he looked at the nearer one); no camera connected (the face stays alive and tries again every 5 seconds). NOT tested: a real camera, the 55-inch TV, factory light, a crowd, `Start_Dal.bat` on Windows.

## Privacy
- Nothing is saved, sent or used to identify anyone. The detector looks for the outline of a person, not a face.
- At a client's venue: written approval from the venue and proper advice on the camera rules first. The only source read on the camera law is a vendor blog (waqi.ai, 30 Nov 2026). Alternative: a motion or distance sensor with no camera (needs its own work).

## Line for the character offer: DRAFT, not in any file or email yet
Only after it has worked on the real Dal, and after Shady's yes.
- AR (one-page offer): «وجه يتفاعل: عيونه تتابع أقرب زائر، ويبتسم له إذا قرّب.»
- EN: "A face that reacts: his eyes follow the nearest visitor, and he smiles when they come close."
- AR (email, formal): «ويمكن أن يكون وجه الشخصية تفاعليًا، فتتابع عيناه أقرب زائر ويبتسم له حين يقترب.»
- EN (email): "The face can also be interactive: the eyes follow the nearest visitor, and the character smiles when they come close."
