# View and control

[Study map](study.md) · [Math and diagnostic guide](foundations.md) · [Evidence](sources.md)

## 10 Orbit & Recenter

Orbit pivot with yaw and pitch. After a real-input deadband and idle delay, turn along shortest arc to stable travel heading. Cap speed, allow disabling and hold undefined heading.

**Check** Look aside, wait, interrupt return immediately. Test ±180° and corners.

## 11 Shoulder Switch

Mirror shoulder laterally in aim space around fixed focus. Sweep entire swap, compress blocked arms. Tune width and duration. Recompute muzzle path independently.

**Check** Swap both ways at pillar. Check upper/lower clearance and camera-visible but muzzle-blocked shots.

## 12 Target Framing

Fit included members' padded bounds. Expand 2D rectangle or use [corner fit](foundations.md) within dolly/lens limits. Widen promptly, delay tightening. Split independent players via #36 if needed.

**Check** Move second actor sideways and nearer. Check nearest corners and readable size with distant outlier.

## 26 Aim-Driven Framing

While retreating frame the aim direction. Project cursor onto gameplay plane or bound aim ray. Blend toward hit with screen-space cap. Filter stick noise. Handle misses at finite range. Use previous stable transform to avoid feedback.

**Check** Walk left aiming right. Verify reticle reaches intended point and pilot stays legible at extremes.

## 27 Gravity Alignment

Up = negative normalized gravity. Retain up in zero gravity. Project heading on new tangent plane. Interpolate stable attitude with explicit half-turn axis, bounded roll and optional comfort horizon.

**Check** Traverse floor↔wall. Check support, horizon and input frame. Study rolls 90°.

## 30 Control Frame Preservation

Capture pre-cut input basis and held direction with movement owner. Preserve world travel through release or intentional redirection, or blend the basis without reversing. Tune release deadband and handoff angle. Respect tank controls and existing mappings.

**Check** Hold forward through both angles. Check path beyond cut. Release and re-press. Study path is baked.

## 31 Pitch-Based Distance

Map pitch to boom and optional FOV curves before collision. Bound arm for shallow angles and readable subject size. Keep compressed length out of pitch control.

**Check** Sweep pitch both ways at rest, under roof and on exit. Check curve knots.
