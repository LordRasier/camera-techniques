# Rooms and traversal

[Study map](study.md) · [Math and diagnostic guide](foundations.md) · [Evidence](sources.md)

## 07 Room Transitions

**Use** Change the framing rules when crossing a doorway.

**Build** Track portal crossings in the directed travel axis. Preserve the current blended pose as the next starting pose. Only ease through space the camera may actually show.

**Tune** Use separate enter and exit planes to prevent chatter. If the rooms cannot share a visible transition, cut and preserve movement using #30.

**Verify** Cross and immediately reverse. Check for a flash of void, a one-frame jump or repeated activation while standing in the doorway.

## 08 Point of Interest

**Use** Show a landmark while preserving the player’s route.

**Build** Blend the player position with a world-space point using a bounded influence from distance, visibility and event priority. Reduce the weight when player margins become unsafe.

**Tune** Prefer one strong landmark. If two compete, retain the winner until another exceeds it by a margin. Unlock on manual look.

**Verify** Approach and retreat past the gold diamond. Verify the next required jump and the whole pilot remain visible when influence peaks.

## 09 Camera Rails

**Use** Reveal a route along an authored path.

**Build** Project progress onto a spline near the previous segment. Map arc length to camera position. Aim at a separately filtered pivot to avoid snapping at tight bends.

**Tune** Tune distance along the rail and how much freedom remains around the tangent. Constrain roll on steep turns.

**Verify** Reverse halfway, pause and traverse a crossing. Inspect the plan view. A near intersection must not send the camera to another branch.

## 22 Auto-Scrolling

**Use** Set the pace independently of player speed.

**Build** Advance a route coordinate using the stage clock. Compose the camera from that coordinate. Explicitly define the permitted playable region as the trailing edge moves.

**Tune** Tune acceleration, maximum scroll speed and recovery space. Decide how pause, checkpoints and slowdown affect the route clock.

**Verify** Wait, sprint, then fall behind. Verify the camera still advances during the wait. RESET is a demonstration rewind, outside the rule.

## 23 One-Way Scrolling

**Use** Keep cleared territory behind the camera.

**Build** Within a segment store progress = max(previous progress, requested progress) along the route. Retain the free axes. Only change direction at authored handoffs.

**Tune** Leave enough rear room for dodges. Choose how to recover stranded players or required pickups. Reset progress on checkpoint load.

**Verify** Walk back after passing the striped posts. Confirm the floor stops even during backtracking and resumes at the old leading edge. Exclude RESET.

## 24 Platform Snapping

**Use** Anchor the view to the last stable landing rather than to the jump apex.

**Build** Cache the accepted support height at takeoff and update on a confirmed landing. Ease the base to the new platform height. Add a fall or upper safety band for exceptional height changes.

**Tune** Debounce one-frame contacts. Decide whether moving platforms transfer their continuous motion. Keep the contact impulse separate.

**Verify** Use the same staircase as #05. Compare camera height before takeoff, at the apex, at contact and after settling. Test a missed ledge.

## 25 Manual Peek

**Use** Inspect a drop while the avatar remains still.

**Build** When look input is held, slide the focus toward the requested direction within the visible world. Rejoin from the evaluated offset on release, jump or interruption.

**Tune** Limit peek distance by hero visibility and define a hold delay for shared controls. Keep this distinct from moving the body.

**Verify** Peek down, cancel halfway and jump. Confirm the lower diamond becomes visible and the character collider never moves because of the peek.
