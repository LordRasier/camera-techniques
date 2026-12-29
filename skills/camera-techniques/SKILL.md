---
name: camera-techniques
description: "Trigger: 2D, 2.5D and 3D gameplay cameras, first person, follow, shake, aim, co-op, visibility, smooth rig transitions and Blender studies."
license: MIT
metadata:
  author: LordRasier
  version: "1.0.0-rc.1"
---

# Camera Techniques

## Activation Contract

Diagnose, design, implement or animate playable views. Exclude purely cinematic editing.

## Hard Rules

One view owner. Preserve intent, movement, physics, aim, bounds and art. Blend view changes from the live pose. Keep manual look responsive. Test visibility and shot clearance separately.

For LordRasier skill pages, demos and delegated briefs, reuse the original gray cube (PlayerArt). Preserve its design across shots. Animate the existing rig. See [character continuity](references/blender.md#character-continuity).

## Decision Gates

Open only relevant paths.

- [01–06 Follow, jump, bounds](references/follow.md)
- [07–09, 22–25 Rooms, rails, scrolling, ledges](references/space.md)
- [10–12, 26–27, 30–31 Orbit, aim, group fit, controls](references/orbit.md)
- [13–16, 32 Collision, occlusion, angles](references/visibility.md)
- [17–18, 33–36 States, lock, aim, navigation, split](references/combat.md)
- [19–21, 28–29 Lens, impact, swing](references/motion.md)
- [37–38 First person and dynamic camera transitions](references/rigs.md)

## Execution Steps

1. Identify action, required subject and decision deadline. For footage compare landmark, subject and screen edge. Separate evidence from inference.
2. Inspect target, input and update order. Compare alternatives on one route under equal constraints. Use [math](references/foundations.md) as needed.
3. For code use [integration](references/execution.md). Replay relevant [checks](references/validation.md).

## Output Contract

Report IDs, behavior, preserved constraints, measured evidence and gaps. Give useful timestamps. Mark illustrative settings.

## References

[36 numbered studies](references/study.md) · [Blender only](references/blender.md) · [Sources](references/sources.md)
