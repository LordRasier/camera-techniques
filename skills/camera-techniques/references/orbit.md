# View and control

[Study map](study.md) · [Math and diagnostic guide](foundations.md) · [Evidence](sources.md)

## 10 Orbit & Recenter

**Use** Allow a deliberate look around the character, then restore travel framing.

**Build** Drive yaw and pitch around a pivot. Restart the idle timer on real look input. Recenter by the shortest angular difference to a stable heading.

**Tune** Use deadband, idle delay, angular speed, and an option to disable automatic return. Avoid idle drift when facing is undefined.

**Verify** Look sideways, wait, then interrupt the return. Check the ±180° boundary and tight corners. The next input must win immediately.

## 11 Shoulder Switch

**Use** See past cover from either side.

**Build** Mirror the lateral shoulder offset in the aim frame, preserving the current focus. Sweep the entire transition and shorten the arm when either side is blocked.

**Tune** Tune side width and swap time. Recompute the actual shot ray from the muzzle to the aim point separately.

**Verify** Swap both ways at a pillar. Inspect top and bottom clearance throughout, then test the case where the camera can see a target but the muzzle cannot.

## 12 Target Framing

**Use** Keep a moving group legible while their separation changes.

**Build** Fit projected subject bounds with padding. In 2D expand the visible rectangle. In 3D use the group fit in foundations and respect maximum dolly and lens limits.

**Tune** Give group members explicit inclusion rules. Zoom out promptly and delay zooming in to avoid breathing. Fall back to #36 for independent players.

**Verify** Send the second target sideways and toward the camera. Check closest corners and apparent subject size with an extra distant outlier.

## 26 Aim-Driven Framing

**Use** Provide context in the aim direction even while retreating.

**Build** Project the cursor onto the gameplay plane or use an aim ray at a bounded distance. Blend toward that world point, limiting displacement in screen space.

**Tune** Filter small stick noise, clamp range and handle the no-hit case. Use a stable previous camera transform to avoid cursor feedback.

**Verify** Walk left while sighting right. Verify the reticle still reaches the intended point and the pilot remains readable at maximum aim.

## 27 Gravity Alignment

**Use** Preserve a meaningful down direction when gravity changes.

**Build** Compute local up from the negative normalized gravity vector. Project forward onto the new tangent plane and interpolate a stable orientation. Keep the last up vector in zero gravity.

**Tune** Limit roll rate and handle a half-turn with an explicit rotation axis. Provide a comfort alternative when full horizon rotation is optional.

**Verify** Cross a floor-to-wall transition both ways. Inspect contact, horizon and input reference during the turn. The study rolls the view through 90 degrees.

## 30 Control Frame Preservation

**Use** Prevent a cut from reversing held movement.

**Build** Capture the pre-cut input basis and held direction. Retain it until stick release or deliberate redirection, or smoothly hand off while preserving travel. Synchronize this with the movement owner.

**Tune** Tune release deadband and the handoff angle. Preserve deliberate tank controls. Changing the input map is a gameplay decision.

**Verify** Hold forward across both angles. Verify the world displacement stays on the same route past the cut. Release and press again. The baked route illustrates the desired result.

## 31 Pitch-Based Distance

**Use** Recover spatial context when the player looks down.

**Build** Map pitch to a boom-distance curve and optionally a separate field-of-view curve. Evaluate these before collision resolution. Keep pitch control independent of the resolved arm length.

**Tune** Choose a minimum arm for low angles and a maximum that preserves actor size. Avoid feedback from roof compression into pitch.

**Verify** Sweep from low to high and back while stationary. Check a low roof, release from obstruction and continuity at curve knots.
