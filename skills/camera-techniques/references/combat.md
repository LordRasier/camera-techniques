# States and target control

[Study map](study.md) · [Math and diagnostic guide](foundations.md) · [Evidence](sources.md)

## 17 State Blending

One owner blends exploration, sprint, combat and aim offsets, boom, orientation and lens from evaluated state. Keep collision live. Set interrupt priority and distinct entry/exit durations. Avoid stacked lag. For rig changes see [38](rigs.md#38-dynamic-rig-transitions).

**Check** Sprint into aim, release midway, take a hit. Inspect first interrupted pose and reticle.

## 18 Lock-On Framing

Frame selected enemy with yaw from horizontal player-to-target vector. Hold last axis near coincidence. Include player bounds. Cap turn speed. Keep selection separate and define sight loss and manual break with #34.

**Check** Circle, cross behind and approach point blank. Measure target error and minimum visible pilot fraction.

## 33 Aim Stabilization

Compute authoritative world aim before recoil, with explicit miss distance. Re-aim displaced camera or cancel rotational noise. Project real aim for reticle. Test muzzle obstruction separately. Offer motion reduction.

**Check** Replay identical bursts against fixed sight. Measure projected error and close-cover parallax.

## 34 Target Reacquisition

After invalidation rank eligible visible candidates by reticle angle, distance and priority. Respect explicit selection, manual unlock, switch margin and grace for transient sight loss. Despawn bypasses grace. Ease to next lock or free look.

**Check** Remove first enemy, repeat with no replacement and manual release mid-transfer.

## 35 Navigation Assist

On request turn toward valid next corner or objective with bounded angular speed. Yield on look, arrival, cancel or route loss. Avoid forced combat steering. Never authorize movement.

**Check** Face away, invoke, cancel midway and retry behind wall. Verify usable next step.

## 36 Dynamic Split Screen

Split above group-fit threshold at minimum legible size. Merge below lower threshold. Interpolate divider between two renders preserving identity, last stable normal at coincidence, separate collisions, labels and safe areas. Budget second pass.

**Check** Separate, cross and reunite. Check seam and assignment. Study uses two offset tracks, games require real views.
