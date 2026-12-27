# Diagnose the camera

Watch the same route with assistance and impulses disabled. Mark the player center, silhouette corners, floor point and next hazard in normalized screen coordinates. Use a viewport-local safe rectangle excluding subtitles, insets and any split divider.

| Symptom | Discriminating test | Start with |
| --- | --- | --- |
| Jitter at constant velocity | Freeze input, compare physics and rendered poses at 30 and 120 Hz | 01, 02 |
| Frame whips on micro turns | Reverse facing without translating and compare lead with zero | 03, 04 |
| Cannot judge a landing | Compare apex and contact against a stationary ledge | 05, 24, 25 |
| Empty space near a doorway | Log view corners before and after the room blend | 06, 07 |
| Corner clips even with a clear center ray | Sweep the lens footprint independently of subject visibility | 13 |
| Pillar hides the pilot without touching the camera | Measure line of sight to head, center and feet | 14, 15, 16, 32 |
| Aim slips during recoil | Compare intended aim, projected reticle and muzzle obstruction | 11, 21, 33 |
| Held input reverses on a cut | Plot world heading and input basis on both sides of the cut | 30 |
| Enemy changes against intent | Trace candidate eligibility separately from view rotation | 18, 34 |
| Co-op characters become too small | Compare fit at minimum readable size before lowering zoom | 12, 36 |

## Solve in a consistent space

Use a single owner to sample post-movement poses, select intent, frame the subject, resolve physical constraints, compose optional feedback and check the final safe area. Apply the actual lens before the final projection. Recheck collision if feedback moves the camera. Preserve manual input over automatic steering. For a teleport clear previous velocity, predictor, lock state when invalid and any stale blend.

**Half-life.** For a stationary goal, the remaining error after time t is initialError × 2^(−t/h). With h = 0.12 s and a step of 4 units, 0.24 s leaves 1 unit. This example does not guarantee identical tracking for moving targets sampled at different rates. Use the same time-stamped path for that comparison.

**Dead zone.** With radius 2 and initial focus 0, a target at 1.5 needs no change. At 3.25 the focus moves to 1.25. Returning to 1.5 leaves it at 1.25. Damping would continue toward its goal during a stop.

**Group fit.** Use a pivot with an orthonormal right, up, forward basis. Measure each required bounding corner (x, y, z) from that pivot, positive z forward. If the camera retreats distance d along negative forward, depth is z + d. Let tx = tan(horizontalFOV / 2), ty = tx / aspect for a horizontal lens. Let sx and sy be usable fractions of the full width and height, centered. Choose the maximum over all corners of

```text
max(abs(x) / (sx * tx) - z,
    abs(y) / (sy * ty) - z,
    near + clearance - z)
```

Respect the minimum supported distance. For an asymmetric HUD project and test each side separately. For orthographic framing use halfHeight ≥ max(abs(y)/sy, abs(x)/(aspect*sx)). Recompute after orientation changes. A blocked rig may have no exact solution. Try a different legal angle, relax optional subject weights or split before losing essential subjects.

**Lens.** For a horizontal sensor width w and focal length f in the same unit, horizontalFOV = 2 atan(w / (2f)). Zoom changes projection at one point. Moving the camera changes the relative size of near and far objects. Compare 19 with 29.

**Readability.** For a specific obstacle, measure the time between first usable visibility and last useful input from a replay. If it is negative, adjust framing or reveal timing before adding motion. Record the test conditions. A positive margin alone does not establish that players can identify the cue.
