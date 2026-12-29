# Follow and anticipation

[Study map](study.md) · [Math and diagnostic guide](foundations.md) · [Evidence](sources.md)

## 01 Direct Follow

For instant anchoring subtract desired world offset from rendered player pose. Pick a centered or biased safe-area anchor. In perspective add a boom and reproject the pivot. All motion transfers to scenery.

**Check** Disable lag and lead. Brake and reverse against #02. Track visor versus tick and posts. Let #06 override at edges.

## 02 Damping

Soften starts and stops once after movement per axis. Add (goal−current)(1−2^(−dt/h)), h half-life in seconds. Snap if h≤0. Carry spring velocity for momentum across goal changes.

**Check** Measure peak running lag, settling and warning margin when braking at #01's marker across tick rates.

## 03 Dead Zone

Ignore idle reversals. Per axis e = player−focus. Advance focus by e−clamp(e,−r,r). For whole-body fit subtract half-size from each radius. Optionally soften entry inside a hard safety limit.

**Check** Move within the box, push both edges and release. Hold the displaced focus. Final study return resets the loop.

## 04 Look-Ahead

Preview travel using separately smoothed velocity × preview seconds, capped below rear margin. Keep direction through small reversals using a threshold. Ignore fleeting dashes if they cause double swings.

**Check** Backpedal, fake a turn, run and count warning frames. Use #26 for opposing aim.

## 05 Vertical Framing

Hold a support band sized for ordinary hops. Follow overflow with separate ascent/descent limits. Reveal landing before commitment. Update reference on landing independently of #20.

**Check** Replay #24's jumps. Low hop keeps horizon still. Tall ascent lifts view before touchdown.

## 06 Camera Bounds

Clamp center per axis to [min+halfView,max−halfView] after zoom. If inverted center and choose padding, cropping or zoom. Confine rotated footprints or irregular spaces explicitly.

**Check** Include shake. Test corners, extreme zoom and widest aspect. Actor leaves center before flags expose void.
