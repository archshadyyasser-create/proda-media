# Lama looks (APPROVED by Shady, 16 Dec 2026)

Seven outfit and hair looks. Shady, 16 Dec: always long abayas, never a jacket; Ramadan ads use look G (loose tarha). Face, beauty mark (her left cheek), skin tone, hair colour, body and height stay as in
`lama/ref/lama_face.png` / `lama_full.png`; only the clothes and hairstyle change. Small gold hoop earrings in every look.
Each file is a 16:9 sheet: full-body front, full-body three-quarter, head-and-shoulders close-up (Nano Banana 3, Flow u/2).

| Look | File | Hair | Outfit | Best for |
|---|---|---|---|---|
| A base | A_base.jpg | long loose waves, side part | open black abaya, cream ribbed top, cream wide trousers, white sneakers | daily reels, booths |
| B | B_camel_bun.jpg | sleek low bun, centre part | camel long belted coat-abaya, ivory blouse and trousers, nude block heels | interiors, hotels |
| C | C_factory_grey_abaya.jpg | low sleek ponytail | long slate-grey linen open abaya, black top and wide trousers, white sneakers | factory, behind the scenes |
| D | D_emerald_waves.jpg | glossy waves over one shoulder | emerald satin open abaya, black top and trousers, black heels | openings, sculptures |
| E | E_navy_straight.jpg | long sleek straight, centre part | navy long blazer-abaya, white shirt, navy trousers, white sneakers | conferences, furniture rental |
| F Founding Day | F_season_halfup.jpg | half-up, soft waves | black abaya with thin gold Najdi-style embroidery, sand inner dress, gold sandals | Founding Day |
| G Ramadan | G_ramadan_tarha.jpg | light black chiffon tarha draped loosely over the head, not pinned or tied, ends over the shoulders, front hair showing | black abaya with thin gold trim, sand inner dress, gold sandals | Ramadan ads only |

Face check (ArcFace / insightface buffalo_l, close-up vs lama_face.png): A 0.86, B 0.77, C 0.80, D 0.86, E 0.81, F 0.80, G 0.84.
Accepted reel frames score 0.64-0.71, so all six are at least as close. Beauty mark, brows, nose, lips, hands checked by eye.

How to use: one look per reel, the same look in every shot of that reel. Make start frames with the look's sheet
as an extra ingredient next to lama_face.png, and keep the look's hair/outfit sentence word for word in the prompt.

Rotation: pick the look that fits the reel's subject (the "Best for" column). If none fits, rotate A, B, D, E week by week.
G only for Ramadan ads; F for Founding Day. Look sheets are also in the browser's IndexedDB `lama_frames` as LOOK_A ... LOOK_G.


Assigned per idea since 20 Dec 2026: see the `look` field in lama/auto/queue.json (never the same look on two reels in a row, except G/F when the season forces it).

27 Dec 2026 (Shady): vary the looks as much as possible so people do not get bored of her; never the same look twice in a row (F included); G (light tarha) and the hair-up look B (low bun) were liked most. Fewer face close-ups, more full-body wide shots (RUNBOOK 0g).
