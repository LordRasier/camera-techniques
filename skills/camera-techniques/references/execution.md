# Integrating with an existing game

Trace camera, input, animation interpolation, respawn and rendering. Match coordinates, units and lens conventions. Configure existing native owners once.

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

Keep unled focus. Bound and ease lead separately. Inset limits by half-view. Reset both states on warp. For fast actors reduce lag or enforce final hard band. Snap pixels only at presentation.

## Third person

1. Resolve pivot and filtered input before assists. Shortest turn = atan2(sin(delta),cos(delta)).
2. Evaluate boom, lens and any alternate poses. For switches solve intermediate poses too. See [eyes and rig transitions](rigs.md) for mode changes.
3. Sweep lens-aware box or sphere, excluding deliberate layers only. Compress immediately. Smooth recovery within live clearance.
4. Sample target visibility separately. Test actual muzzle path. Preserve damage and projectile origin.
5. Bound feedback, reproject, retest clearance. Draw HUD from final view except a deliberate stabilized sight.

## Engine entry points

Confirm installed versions against [sources](sources.md).

- **Godot 4** Camera2D drag margins, limits, smoothing. Inspect actual screen center. Put Camera3D directly under SpringArm3D for automatic shape or supply one. Verify mask. Use SubViewports for co-op.
- **Cinemachine 3** Position Composer bands, Orbital Follow, Third Person Follow, Group Framing, Third Person Aim. Decollider for clearance, Deoccluder for sight, ClearShot for selection. Sync Brain and target interpolation.
- **Unreal** Spring Arm collision. Order modifiers under one manager. Separate input and offsets, log active sources, blend from current pose, avoid duplicate lag.
