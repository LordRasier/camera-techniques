# States and target control

[Study map](study.md) · [Math and diagnostic guide](foundations.md) · [Evidence](sources.md)

## 17 State Blending

**Use** Move among exploration, aim, combat and sprint framing.

**Build** Give one owner the resolved pose. Blend offsets, boom length, orientation and lens from the current evaluated state. Keep collision checks active throughout the transition.

**Tune** Define interruption priorities and different entry and exit durations. Avoid chaining independent follow filters.

**Verify** Sprint into aim, release during the blend and take a hit. Verify the first pose after interruption is continuous and the crosshair remains valid.

## 18 Lock-On Framing

**Use** Make the selected enemy the stable anchor during circling.

**Build** Derive yaw from the horizontal vector between actor and target. Retain the last valid axis near zero separation. Account for player bounds alongside the lock point.

**Tune** Limit rotation speed and separate camera framing from target selection. Define how manual break and loss of sight interact with #34.

**Verify** Circle a target, cross behind it, then approach point blank. Track target error and the minimum visible fraction of the pilot.

## 33 Aim Stabilization

**Use** Keep the intended aim point stable under camera motion.

**Build** Establish the intended world point before cosmetic disturbance. Re-aim the displaced camera at that point or cancel rotational noise. Project the actual aim point to place the reticle.

**Tune** Use an explicit no-hit distance. Preserve authoritative aim and check muzzle obstruction independently. Provide a motion reduction option.

**Verify** Compare the two identical bursts with a fixed reticle. Measure projected target error during each. Aim into close cover and check parallax.

## 34 Target Reacquisition

**Use** Maintain a valid combat target after a loss.

**Build** On invalidation score eligible, visible candidates by reticle angle, distance and priority. Respect explicit target selection, loss grace and manual unlock. Ease toward the new lock point.

**Tune** Separate temporary line-of-sight loss from despawn. Use a switch margin for nearly tied candidates and return to free look if none qualify.

**Verify** Drop the selected target and watch the reticle acquire the second. Repeat with no candidates and with a manual release during the handoff.

## 35 Navigation Assist

**Use** Orient the view toward the next useful route direction on request.

**Build** Select a valid route waypoint and turn the camera toward it using bounded angular speed. Release on fresh look input, completion, cancellation or loss of the route.

**Tune** Decide whether the next corner or final objective is the more helpful cue. Preserve character movement. Avoid forcing the assist in combat.

**Verify** Invoke while facing away, cancel midway and repeat behind a wall. Confirm the turn reveals a usable next step and never authorizes movement.

## 36 Dynamic Split Screen

**Use** Let co-op players separate without shrinking them into illegibility.

**Build** Measure group fit at the smallest acceptable actor size. Split above one separation threshold and merge below a lower one. Render two views and interpolate the dividing boundary while preserving player order.

**Tune** Hold the last stable normal when positions coincide. Allow separate camera collision, labels and safe areas. Budget the second render pass.

**Verify** Move apart, cross paths and reunite. Check seam jitter and player identity. The study visualizes a vertical split using two offset scenery tracks. A game needs actual per-player views.
