# Follow and anticipation

[Study map](study.md) · [Math and diagnostic guide](foundations.md) · [Evidence](sources.md)

## 01 Direct Follow

**Use** Anchor the pilot when immediate control matters. A fixed screen point gives a stable read on input but transfers every movement to the scenery.

**Build** Solve focus = sampled player position − desired on-screen offset in world units. Use the same interpolated pose as the renderer. In perspective use a pivot plus an arm and project the pivot back to the frame.

**Tune** Choose a centered or biased anchor from the safe area. Disable lag and lead before comparing against #02.

**Verify** Brake and reverse. Track the visor center against the tick while the posts slide. At a level edge allow #06 to override.

## 02 Damping

**Use** Soften starts and stops when scenery accelerates too abruptly.

**Build** Update each axis with c += (goal − c) × (1 − 2^(−dt/h)), with half-life h in seconds. Snap for h ≤ 0. Filter the camera pose once after movement.

**Tune** Measure the largest lag at running speed. For momentum across a goal change, carry spring velocity instead of chaining two filters.

**Verify** Brake at the same marker as #01. Measure settling time and the smallest remaining margin before the next hazard. Repeat at different tick rates.

## 03 Dead Zone

**Use** Ignore little reversals and idle motion.

**Build** Let e = player − focus. For each axis add e − clamp(e, −radius, radius) to focus. Subtract the subject half-size if the whole body must fit the box.

**Tune** Use independent horizontal and vertical extents. A soft outer band can ease entry, with a final hard limit at the safety edge.

**Verify** Move inside the rectangle, press both edges and release. The camera should hold its new location. The final return in this study resets the loop.

## 04 Look-Ahead

**Use** Show more runway in the direction of travel.

**Build** Compute a bounded lead from velocity times preview seconds. Smooth the lead separately before adding it to focus. Carry the previous sign through brief reversals.

**Tune** Set a turn threshold and a lead cap smaller than the available rear margin. Ignore short dashes if they would swing the frame twice.

**Verify** Backpedal, fake a turn, then run. Log frames of advance warning before a hazard. Use #26 if aim and travel disagree.

## 05 Vertical Framing

**Use** Keep short hops legible while still allowing high climbs and falls.

**Build** Hold a reference platform and a vertical band. Move on overflow using different rise and fall limits. Release the bottom bound early enough to show the intended landing.

**Tune** Size the band against a normal jump. Apply landing changes to the reference, independently of impact motion in #20.

**Verify** Compare identical jumps in #24. The first hop leaves the horizon still. Tall jumps should move the rising view before the feet touch down.

## 06 Camera Bounds

**Use** Avoid showing the edge of authored content.

**Build** For a rectangular 2D level clamp the center to [min + halfView, max − halfView]. Recompute after zoom. If the interval inverts, center that axis and choose padding, crop or a different zoom explicitly.

**Tune** Use the footprint of the rotated view or a camera confiner for irregular rooms. Include shake in the final bounds test.

**Verify** Push into each corner at extreme zoom and the widest aspect. The pilot should leave center before the view crosses the flags.
