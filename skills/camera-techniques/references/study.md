# Study map

The Blender scenes are numbered by technique. Frames start at 1. The last playable frame is 300 at 50 fps. Compare times using (frame − 1) / 50. The sample frames below describe these original animations. IDs 01–21 preserve the order of [Daniel Davis’s reference](sources.md). IDs 22–36 are independent extensions. Timing describes the demonstration and does not prescribe gameplay settings.

| ID | Recipe | Watch for | Sample frames |
| --- | --- | --- | --- |
| 01 | [Direct Follow](follow.md#01-direct-follow) | Watch the floor marks. The pilot stays centered. | 14, 78, 124 |
| 02 | [Damping](follow.md#02-damping) | The pilot brakes first. The camera catches up. | 75, 91, 120 |
| 03 | [Dead Zone](follow.md#03-dead-zone) | The frame moves only at the edges of the box. | 12, 58, 148 |
| 04 | [Look-Ahead](follow.md#04-look-ahead) | Room opens ahead of each change of direction. | 30, 81, 143 |
| 05 | [Vertical Framing](follow.md#05-vertical-framing) | Small hops keep the ground still. Tall jumps lift the view. | 13, 66, 114 |
| 06 | [Camera Bounds](follow.md#06-camera-bounds) | The view stops at the flags. The pilot keeps going. | 1, 74, 151 |
| 07 | [Room Transitions](space.md#07-room-transitions) | Cross the gate to reveal the next room. | 60, 76, 94 |
| 08 | [Point of Interest](space.md#08-point-of-interest) | The beacon draws the view away from the pilot. | 30, 108, 211 |
| 09 | [Camera Rails](space.md#09-camera-rails) | Follow the curved track past the gates. | 1, 72, 133 |
| 10 | [Orbit & Recenter](orbit.md#10-orbit--recenter) | Look around the pilot, pause, then return. | 1, 84, 173 |
| 11 | [Shoulder Switch](orbit.md#11-shoulder-switch) | Swap sides to see around the barricade. | 33, 80, 123 |
| 12 | [Target Framing](orbit.md#12-target-framing) | The view widens as the two cubes move apart. | 1, 105, 198 |
| 13 | [Camera Collision](visibility.md#13-camera-collision) | The boom retracts when the rear wall closes in. | 1, 76, 120 |
| 14 | [Occlusion Handling](visibility.md#14-occlusion-handling) | The camera rises to see past the barrier. | 1, 63, 116 |
| 15 | [Silhouette Reveal](visibility.md#15-silhouette-reveal) | The hidden part of the pilot stays outlined. | 1, 73, 111 |
| 16 | [Obstacle Fading](visibility.md#16-obstacle-fading) | The barrier fades while it blocks the pilot. | 1, 73, 111 |
| 17 | [State Blending](combat.md#17-state-blending) | Watch distance and angle change with the task. | 1, 76, 141, 201 |
| 18 | [Lock-On Framing](combat.md#18-lock-on-framing) | The enemy holds center as the pilot circles. | 1, 76, 151 |
| 19 | [Speed-Based FOV](motion.md#19-speed-based-fov) | The lens widens as the floor marks speed up. | 1, 76, 151 |
| 20 | [Landing Spring](motion.md#20-landing-spring) | Watch the horizon dip and recover at contact. | 55, 81, 88, 108 |
| 21 | [Directional Shake](motion.md#21-directional-shake) | Each hit kicks the frame along a different axis. | 61, 73, 84, 223 |
| 22 | [Auto-Scrolling](space.md#22-auto-scrolling) | The world scrolls even while the pilot waits. | 1, 41, 171 |
| 23 | [One-Way Scrolling](space.md#23-one-way-scrolling) | Backtracking leaves the camera at its furthest point. | 94, 146, 221 |
| 24 | [Platform Snapping](space.md#24-platform-snapping) | Camera height changes only after each landing. | 56, 80, 99 |
| 25 | [Manual Peek](space.md#25-manual-peek) | Look down over the edge while standing still. | 55, 128, 232 |
| 26 | [Aim-Driven Framing](orbit.md#26-aim-driven-framing) | Aim away from the direction of travel. | 1, 39, 114 |
| 27 | [Gravity Alignment](orbit.md#27-gravity-alignment) | The new gravity turns the horizon under the pilot. | 66, 100, 155 |
| 28 | [Swing Arc Framing](motion.md#28-swing-arc-framing) | Camera pitch follows the swing through the trough. | 1, 76, 151 |
| 29 | [Anticipation Pullback](motion.md#29-anticipation-pullback) | Close in during the charge. Pull away at launch. | 95, 114, 157 |
| 30 | [Control Frame Preservation](orbit.md#30-control-frame-preservation) | Hold forward across the cut. The route stays straight. | 105, 109, 161 |
| 31 | [Pitch-Based Distance](orbit.md#31-pitch-based-distance) | Looking down pulls the camera out for more context. | 1, 128, 205 |
| 32 | [Best Shot Selection](visibility.md#32-best-shot-selection) | A blocked view hands off to a clearer angle. | 51, 57, 133, 235 |
| 33 | [Aim Stabilization](combat.md#33-aim-stabilization) | The scenery shakes. The reticle stays on target. | 53, 203 |
| 34 | [Target Reacquisition](combat.md#34-target-reacquisition) | When the first enemy drops, the next one takes focus. | 88, 110, 141 |
| 35 | [Navigation Assist](combat.md#35-navigation-assist) | A navigation request turns the view toward the beacon. | 32, 97, 146 |
| 36 | [Dynamic Split Screen](combat.md#36-dynamic-split-screen) | Separate the views, then reunite them on approach. | 1, 60, 113, 248 |
