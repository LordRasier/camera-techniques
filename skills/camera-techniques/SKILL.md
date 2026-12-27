---
name: camera-techniques
description: "Design, diagnose, implement or animate gameplay cameras for 2D, 2.5D and third-person 3D games. Use for follow lag, jump framing, camera shake, combat lock-on, visibility, transitions, co-op views, or the 36 editable Blender studies. Excludes first-person rigs and purely cinematic editing."
---

# Camera Techniques

Choose the information the player needs before moving the view. Identify the player’s action, the subject that must stay visible and the last moment when the next decision is still possible.

## Start with the symptom

- Diagnose a clip using observable evidence. Compare a fixed world landmark, the subject and a screen edge. Label uncertain causes. An intact silhouette does not establish that a shot is possible.
- For implementation, inspect existing target, input and camera ownership. Preserve movement, aim, physics, level boundaries and art direction unless the requested change requires otherwise. Read [foundations](references/foundations.md) and [implementation](references/execution.md).
- For an ID or example, use the [numbered study map](references/study.md). Use [Blender](references/blender.md) to generate a selected set or the full gallery. A game implementation does not require Blender.
- For a design review or a request for alternatives, compare solutions against the same route and constraints. Keep observed values separate from illustrative settings.

| Problem | Recipes |
| --- | --- |
| Lag, dead zones, anticipation, jumps and level edges | [01–06 · Follow](references/follow.md) |
| Doors, landmarks, rails, scroll rules, landing anchors and ledges | [07–09, 22–25 · Traversal](references/space.md) |
| Orbit, cover, group fit, aiming, gravity, direction during cuts and pitch | [10–12, 26–27, 30–31 · View and control](references/orbit.md) |
| Wall clipping, hidden actors and alternative angles | [13–16, 32 · Visibility](references/visibility.md) |
| State transitions, target choice, navigation and split views | [17–18, 33–36 · Target control](references/combat.md) |
| Speed, landing, impacts, swinging and launch | [19–21, 28–29 · Motion](references/motion.md) |

## Check the result

Use the relevant [tests](references/validation.md). Report the IDs, the chosen behavior, what was preserved, evidence from the test and any untested conditions. Give timings or source frames when they help reproduce the observation. Cite [sources and limits](references/sources.md) for design provenance.
