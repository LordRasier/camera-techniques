# Rooms and traversal

[Study map](study.md) · [Math and diagnostic guide](foundations.md) · [Evidence](sources.md)

## 07 Room Transitions

Detect directed portal crossing with distinct enter/exit planes. Blend from the displayed pose only through legal space. For disjoint rooms use #38 or an authored masked cut with #30.

**Check** Cross, reverse and linger. Reject void flashes, jumps and repeated triggers.

## 08 Point of Interest

Weight a landmark against player position by range, visibility and priority. Reduce influence at unsafe margins. Retain one winner until clearly beaten. Release on manual look.

**Check** Approach and retreat past the diamond. At peak influence check whole pilot and next jump.

## 09 Camera Rails

Project near the previous spline segment. Map arc length to position. Filter aim pivot separately at bends. Tune tangent freedom and distance. Limit roll on slopes.

**Check** Pause, reverse midway and cross a junction. Confirm branch continuity in plan view.

## 22 Auto-Scrolling

Advance route from stage clock independent of player. Define playable region behind the moving edge, acceleration, speed cap, recovery room, pause, slowdown and checkpoint behavior.

**Check** Wait, sprint and lag behind. View advances even waiting. Exclude demo RESET.

## 23 One-Way Scrolling

Store max(previous,requested) segment progress. Leave other axes free. Change direction only at authored handoffs. Allow rear dodges, stranded player and pickup recovery. Reset on checkpoint load.

**Check** Backtrack past stripes. Floor holds until old leading edge. Exclude RESET.

## 24 Platform Snapping

Cache support height at takeoff. Ease to confirmed landing only. Debounce fleeting contacts, choose moving support inheritance and keep impact separate. Add exceptional rise/fall protection.

**Check** Replay #05 staircase. Compare takeoff, apex, contact and settle. Miss a ledge.

## 25 Manual Peek

On held look offset focus within world and hero visibility. Delay shared controls. Return from actual offset on release, jump or interrupt. Never move collider.

**Check** Look down until lower diamond appears. Cancel midway and jump.
