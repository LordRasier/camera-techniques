# Visibility and obstruction

[Study map](study.md) · [Math and diagnostic guide](foundations.md) · [Evidence](sources.md)

## 13 Camera Collision

**Use** Protect the near plane against walls and corners.

**Build** Sweep a volume from pivot to desired boom tip using the camera collision mask. Limit the arm to hit distance minus clearance. Resolve initial overlaps before sweeping.

**Tune** Compress promptly. Smooth recovery only inside the currently safe length. The inset shows the moving wall, pilot and arm end.

**Verify** Back into a corner and slide along it. Check the entire near plane, including a widened lens. Test a door closing on the rig.

## 14 Occlusion Handling

**Use** Restore a blocked sightline even when the camera itself is clear.

**Build** Check several target samples. Score valid lateral or elevated candidates by visible fraction, travel cost, framing error and continuity. Sweep the path to the winner.

**Tune** Require a sustained obstruction before changing sides. Grant manual look priority and recheck body clearance with #13.

**Verify** Cross a pillar and a thin pole. Count invisible frames and view reversals. The study demonstrates elevation above the same barrier as #15 and #16.

## 15 Silhouette Reveal

**Use** Reveal the hidden portion of a known character without moving the viewpoint.

**Build** Render eligible meshes with depth testing against scene depth. Draw the occluded portions in a second pass using an outline, stencil or fill. Exclude self-occlusion and unauthorized targets.

**Tune** Choose contrast and pattern against the actual background. Keep revealed details within the game’s information rules.

**Verify** Move the wall across half the actor, then clear it. Check self-overlap and that the mask disappears. The Blender overlap graphic illustrates the cue.

## 16 Obstacle Fading

**Use** Keep the surroundings readable by fading an intervening surface.

**Build** Collect occluders along camera-to-subject segments. Hold per-view fade targets, then restore each object when no subject still requires it. Preserve collisions and gameplay visibility.

**Tune** Use an opacity ramp or stable coverage dithering. Check shadows and depth writes. Use local material overrides for split views.

**Verify** Stack two walls and remove them in opposite order. Verify both return to baseline. This Workbench preview opens thin horizontal strips.

## 32 Best Shot Selection

**Use** Pick a clearer view from a set of authored angles.

**Build** Reject illegal camera volumes. Score remaining views by visible subject fraction, screen margins and composition. Retain the current view until a challenger wins by a margin for a given dwell time.

**Tune** Set a minimum hold duration with an immediate escape for total occlusion. Use a cut only if spatial continuity and controls are handled.

**Verify** Move an obstacle across camera A, pause at a tie, then clear it. Count switches. This example cuts to B and back on a scripted schedule.
