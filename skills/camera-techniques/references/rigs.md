# Gameplay rigs

Runtime extensions to the [36 Blender studies](study.md). Distinct from #17 tuning a single rig.

## 37 First Person

Own yaw and pitch in the controller. Apply mouse deltas once, integrate stick rates in seconds, clamp pitch and preserve heading across wrap. Sample the rendered capsule plus a validated local eye offset. Follow actual stance, stairs, crouch clearance and moving supports. Isolate head animation. Never lag deliberate look.

Sweep the eye and near-plane footprint during lean and stand-up. Keep out of walls without pushing through the actor. Hide local head or shell before the lens enters it. Preserve shadows, reflections and other players. Give hands or tools a separate presentation lens if needed. Resolve aim from the gameplay view, then test the muzzle to that point. Cover wins even with visible hands.

Keep horizon and preferred FOV stable. Offer reduced bob, roll, shake and sprint zoom including zero. Keep sights accurate with effects off.

**Check** Turn on the first input sample. Duck under cover, rise into a low roof, hug a corner, jump and respawn. Measure pose error relative to the live eye, look delay, clipping, sight drift and self-visibility.

## 38 Dynamic Rig Transitions

Switch follow ↔ room overview, orbit ↔ shoulder ↔ eyes or chase ↔ tactical. Separate request from commitment. Prioritize explicit controls, debounce zone boundaries, retain unlock and define return ownership.

1. Capture the last displayed pose, lens, subject anchor, velocity and opacity. Evaluate the destination live every step. Use offsets in a common moving frame so travel and manual look continue once.
2. For duration D in seconds, clamp u = elapsed/D. Ease with u²(3−2u), shortest rotation (quaternion or wrapped yaw), continuous height, distance and lens. For a reversal carry current derivatives with a bounded Hermite or damped spring. Retarget from the evaluated pose, never the old endpoint. Finish at the live destination.
3. Sweep every intermediate pose and near plane. Arc around blockers. If no safe path or projection types differ, crossfade two valid views with aligned subject size and position. For perspective at depth d match ortho height 2d tan(verticalFOV/2). Avoid a raw projection flip. Render UI once. A wall invalidating the current pose takes safety priority.
4. Fade the local shell across a clearance interval outside its volume. Restore only after exit. Preserve held world direction per #30, aim per #33 and one input owner. On interrupt, loss or cancel, blend to a legal fallback. Clear history on true teleport. Offer shorter travel or a dissolve for reduced motion.

**Check** Interrupt at entry, midpoint and near completion. Reverse at a doorway while moving and aiming. Repeat at 30/60/120 Hz. Inspect worst translation, angle, FOV, projected anchor, alpha and velocity steps against ordinary travel. Log invalid poses, double input, blackout or stale frames. Confirm endpoint and input response after release.
