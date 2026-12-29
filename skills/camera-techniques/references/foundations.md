# Diagnose the camera

Disable assist and impulses on identical routes. Mark center, silhouette corners, floor and hazard in viewport coordinates. Exclude insets, captions and split seam.

| Symptom | Isolate | IDs |
|---|---|---|
| Jitter at speed | Freeze input, compare physics/render at 30/120 Hz | 01–02 |
| Whip | Reverse facing in place without lead | 03–04 |
| Blind jump | Apex vs contact relative to ledge | 05,24–25 |
| Door void | View corners across blend | 06–07 |
| Clear ray, clipped wall | Lens sweep | 13 |
| Hidden pilot | Head/center/feet rays | 14–16,32 |
| Recoil drift | Aim, reticle and muzzle separately | 11,21,33 |
| Cut reversal | Held input basis vs world heading | 30,38 |
| Wrong enemy | Eligibility vs rotation | 18,34 |
| Tiny co-op actors | Fit before zooming | 12,36 |
| Eye drift | Compare live eye and look to output | 37 |

## Solve in a consistent space

One owner samples post-movement → intent → framing → constraints → optional feedback → final safe projection with actual lens. Recheck geometry after offsets. Manual look wins. On teleport clear stale blend, velocity, prediction and invalid lock.

**Half-life.** Stationary error E·2^(−t/h). At h=.12 s, 4 becomes 1 after .24 s. Compare moving targets on the same timed path.

**Dead zone.** Radius 2, focus 0. At 1.5, 3.25, 1.5 focus becomes 0, 1.25, 1.25. Damping keeps settling after stops.

**Group fit.** Transform all required corners into orthonormal pivot coordinates (right,up,forward) = (x,y,z). Retreat d makes depth z+d. For horizontal FOV set tx=tan(FOV/2), ty=tx/aspect. For centered usable width and height fractions sx,sy choose largest over corners and minimum arm:

```text
d ≥ max(|x|/(sx·tx)−z, |y|/(sy·ty)−z, near+clearance−z)
orthographic halfHeight ≥ max(|y|/sy, |x|/(aspect·sx))
```

Recompute after turns. Test asymmetric HUD sides separately. If blocked change legal angle, relax optional subjects or split.

**Lens.** Horizontal FOV=2 atan(sensorWidth/(2·focalLength)) in matching units. Zoom changes projection, dolly also changes parallax (#19 vs #29).

**Readability.** Log last useful input time minus first usable hazard visibility and conditions. Negative demands earlier reveal or reframing. Positive alone cannot prove recognition.
