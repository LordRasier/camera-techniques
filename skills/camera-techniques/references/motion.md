# Speed and impact

[Study map](study.md) · [Math and diagnostic guide](foundations.md) · [Evidence](sources.md)

## 19 Speed-Based FOV

**Use** Use changing perspective to convey acceleration.

**Build** Feed filtered horizontal speed through a bounded response curve. Interpolate the field angle, then derive lens length from the sensor and angle. Keep the physical boom independent.

**Tune** Cap the rate and preserve the player’s preferred resting field. Allow reduced or disabled variation. Avoid stacking sprint lens changes from #17.

**Verify** Replay the same course at fixed and dynamic FOV. Compare parallel lanes and apparent cube size. Check peripheral clipping while braking.

## 20 Landing Spring

**Use** Give ground contact weight without coupling the follow target to the impact.

**Build** Detect a real airborne-to-grounded event. Add one bounded vertical impulse from downward contact speed to a damped spring. Clear its velocity on teleport.

**Tune** Limit near-ground motion. Skip stairs and ground jitter. Keep a zero-amplitude setting and never alter the physical collision time.

**Verify** Watch the horizon against the landing frame. Check a short drop, repeated jumps and a landing against a ceiling. Confirm no residual drift.

## 21 Directional Shake

**Use** Communicate where an impact came from.

**Build** Project the chosen recoil direction onto the camera right and up axes. Drive a short decaying impulse with this sign and sum simultaneous impulses under an amplitude cap.

**Tune** Choose whether to show the push or the reaction. Preserve gameplay aim separately. Scale translation and rotation independently for comfort.

**Verify** Compare hits from opposite directions. Verify return to rest and repeat with shake disabled. The impact source and direction must still be readable.

## 28 Swing Arc Framing

**Use** Make an airborne arc readable through camera pitch and composition.

**Build** Derive a continuous phase from the swing or its tangent. Use a profile for pitch and another for the player’s vertical screen position. Keep the release direction visible.

**Tune** Flatten pitch near the bottom and bound roll. Blend from the current pose on early release. Preserve a useful view of the landing zone.

**Verify** Compare the two ends and the trough. Ensure the cable stays attached and the pilot remains in frame. Interrupt near an apex.

## 29 Anticipation Pullback

**Use** Show stored energy and release using distance.

**Build** Bring the camera closer during a charge. At release extend the boom briefly and settle. Drive both envelopes from the action clock while the lens stays fixed.

**Tune** Cap approach by near-plane visibility and limit retreat using #13. Cancel back to rest without emitting the release kick.

**Verify** Compare with #19. Observe the charge before displacement. Test an aborted charge and a launch against a wall.
