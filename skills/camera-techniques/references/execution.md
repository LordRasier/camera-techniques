# Integrating with an existing game

Locate the active camera, player controller, animation interpolation, cut or respawn handling and render path. Match existing coordinates, units and lens convention. When a native rig already owns a feature, configure it there. Avoid stacking dead zones, look-ahead and smoothing in both engine and application.

## Reference update for an axis

```python
from math import expm1, log

def step(focus, current, player, radius, lead, half_life, dt, lo, hi):
    if dt < 0 or radius < 0:
        raise ValueError("Check time and dead-zone units")
    focus += max(0, player - focus - radius) + min(0, player - focus + radius)
    goal = focus + lead
    k = 1 if half_life <= 0 else -expm1(-log(2) * dt / half_life)
    view = current + (goal - current) * k
    return focus, min(hi, max(lo, view)) if lo <= hi else (lo + hi) / 2
```

Keep the unled focus as state. Pass a bounded, separately eased lead and center limits inset by the current half-view. Reset both focus and current on a warp. Shorten lag or enforce a final no-pass band for fast movers. For fixed pixel art keep continuous motion state and apply snapping only at the presentation layer.

## Third person

1. Resolve pivot and input heading before assistance. For a turn use the signed shortest angle atan2(sin(delta), cos(delta)). Detect true manual input after stick filtering.
2. Build the current mode's desired boom and lens. Score alternate legal poses for visibility only when needed. For a switch, evaluate intermediate poses too.
3. Sweep a sphere, box or lens-aware volume to the proposed position. Exclude only deliberate layers. If blocked, compress to the safe hit distance now. Ease recovery but never exceed the current clear length.
4. Use target samples to measure visibility separately. A visible camera ray can coexist with a blocked weapon. Test the real muzzle path. Do not change damage or projectile origin to conceal a framing error.
5. Apply bounded cosmetic motion. Reproject the subjects and recheck geometry. Render HUD using the final projection, except a deliberate stabilized sight.

## Engine entry points

- **Godot 4**. Camera2D drag margins, limits and smoothing cover simple follow. Inspect the actual screen center when smoothing is on. Keep Camera3D directly under SpringArm3D for its automatic camera shape, or supply a shape. Verify the collision mask. Use SubViewports for simultaneous co-op views.
- **Unity Cinemachine 3**. Position Composer handles framing bands. Use Orbital Follow for orbit, Third Person Follow for shoulder, Group Framing for fit and Third Person Aim for stabilized sight. Separate Decollider body clearance from Deoccluder visibility. ClearShot selects among candidates. Coordinate the Brain update with the target's interpolation.
- **Unreal**. Use a Spring Arm for collision-tested distance and one view owner for ordered modifiers. Separate view offsets, input and camera manager responsibilities. On a modifier transition blend from the current pose, log active sources and avoid duplicate lag.

Check the project's installed versions before naming engine APIs. See [source notes](sources.md).
