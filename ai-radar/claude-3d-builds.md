# Claude 3D Builds (Anthropic, 21 Dec 2026) — for PRODA furniture, counters and statue parts

What it is (VentureBeat / MacRumors / AlternativeTo, 21 Dec 2026; beta): inside a Claude chat, describe a physical object
or upload a photo, sketch or existing CAD file; Claude builds an editable 3D model. You can pin comments on parts, change
dimensions, go back to earlier versions, split assemblies into components, run physics and finite-element-style stress
tests (deflection, bending points) and export for 3D-printing slicers and external CAD tools. Exact export formats are not
published. Plans: Pro, Max and Ultra (Shady is on Ultra, so it is included). Uses much more plan usage than a normal chat;
plan limits are doubled until 3 Jan 2027 16:00 PT.

Not tested by the radar: the automated browser is not allowed to type on claude.ai, so it must be started from Shady's
Claude app (or a Claude chat he opens).

## Where it fits at PRODA
- Booth furniture and counters before factory-cutlist: get a quick 3D the client can see and a sanity stress test on tops,
  shelves and cantilevers. The cut list, sheet nesting and DXF still come from the factory-cutlist skill (exact sizes).
- Dal statue and sculpture sub-parts (steel pipe arms/legs, TV housing): check that brackets and frames hold.
- Not for final renders (blender-render-craft / 3ds Max) and not a replacement for a structural engineer on anything
  load-bearing or public: Anthropic itself says to test load-bearing parts physically.

## Prompt template (real case used for the radar)
"Use Claude 3D Builds. Build an editable 3D model of an exhibition booth reception counter for our factory: overall
2400 mm long, 600 mm deep, 1100 mm high. Front face gently curved outward (8 m radius in plan), side panels straight.
Body: 18 mm MDF panels on a welded 40x40x2 mm steel square-tube frame (posts at the four corners and one in the middle,
top and bottom rings, one mid rail). Top: 25 mm solid-surface slab, 2500 x 650 mm, 50 mm overhang at the front and both
ends. Toe kick 100 mm high, set back 50 mm. Inside: one fixed shelf at 700 mm, open back for staff. A 600 x 200 mm recess,
10 mm deep, centred on the front face for a logo. Split it into components, show the steel frame separately, run a stress
test with two people (2 x 90 kg) leaning on the front edge of the top, and tell me the export formats you can give for CAD and CNC."

Check after it answers: every dimension against the prompt; which formats it exports (STEP/DXF are what the factory needs;
STL/OBJ only for printing or Blender); then hand the sizes to factory-cutlist for the real cut list.
