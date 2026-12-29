# ![Camera Techniques by LordRasier](media/banner.png)

**Make the next jump, threat or turn easier to read.** Explore 38 gameplay camera techniques with animated examples, implementation notes and editable Blender scenes.

[Interactive drone demo](demo/overlook.html) · [Compare all 38](demo/index.html) · [Gallery](#gallery) · [Blender projects](#edit-in-blender) · [Install](#install)

## From the bridge to the drone

A gap stops the pilot at the fork. Look up to find a survey drone, follow it above the bridge and spot the gold relay on the left. The camera returns as the pilot rounds the corner. Both takes use exactly the same animated route.

| [37 First Person](skills/camera-techniques/references/rigs.md#37-first-person) · [MP4](media/clips/37-first-person.mp4) | [38 Dynamic Rig Transitions](skills/camera-techniques/references/rigs.md#38-dynamic-rig-transitions) · [MP4](media/clips/38-dynamic-rig-transitions.mp4) |
| --- | --- |
| ![The view enters the pilot's eyes, crosses the gap and follows the drone.](media/gallery/37-first-person.gif) | ![The camera rises from the pilot's shoulder and returns along the alternate route.](media/gallery/38-dynamic-rig-transitions.gif) |
| Follow the jump with a level horizon. The suspension moves independently of the eye point. | Keep the fork in sight while the drone takes over. Watch the pilot lean into the return. |

The GIFs show different excerpts. For a synchronized comparison, open **37** in [Camera Lab](demo/index.html) and select **Compare**. Each full take runs for 15 seconds at 60 fps.

Download [Overlook](demo/overlook.html) and open it locally in a WebGL 2 browser. Pause at **Ascent**, select **Drone**, then select **Eyes** before the transition finishes. The new move starts from the current view. Select **Sequence** to rejoin the shot.

[Edit both takes in Blender](examples/Overlook.blend) · [Animation controls and build instructions](drone/README.md)

## The pilot across all 38 studies

![The same dark gray cube from the front, three-quarter view, side and rear.](media/player-reference.png)

Each skill page uses the same **PlayerArt** model whenever the pilot appears. The hull, visor, lime eyes, vents and three roof stripes stay consistent. The pilot shifts its gaze, leans into turns and compresses on landing. [Reuse the model and verify continuity](drone/README.md#shared-pilot).

## Follow the swing

![A dark cube raises its eyebrows, stretches through the low point and winks as the camera follows the arc.](media/gallery/28-swing-arc-framing.gif)

Watch the horizon as the pilot passes through the bottom of the swing. The camera changes pitch to keep the next part of the arc visible. At the two highest points, look for the closed eyes and the wink. The hull and visor have their own animation controls, so you can change those poses without changing the route.

[Read the swing recipe](skills/camera-techniques/references/motion.md#28-swing-arc-framing) · [Watch the MP4](media/clips/28-swing-arc-framing.mp4)

## Compare two cameras

Download [Camera Lab](demo/index.html) as a raw HTML file and open it locally. The player contains all 38 clips and works offline. Choose **05 Vertical Framing**, select **Compare**, then choose **24 Platform Snapping**. At **0.5×**, watch the platform edge as the pilot takes off. In 05 the view moves during tall jumps. In 24 it waits for the landing. With clips of different lengths, the second video changes speed to match the first video's relative progress.

The [54-second overview](media/Camera-Techniques.mp4) and [study map](skills/camera-techniques/references/study.md) cover studies 01–36. The [Overlook timeline](drone/README.md) covers 37–38.

## Gallery

Expand a group to see its loops. Each title links to implementation guidance, tuning parameters and checks. The dark cube is the player. Red cubes mark opponents, and gold diamonds mark destinations or anchors.

<details>
<summary><strong>01–04 · Following the player</strong></summary>

| [01 Direct Follow](skills/camera-techniques/references/follow.md#01-direct-follow) · [MP4](media/clips/01-direct-follow.mp4) | [02 Damping](skills/camera-techniques/references/follow.md#02-damping) · [MP4](media/clips/02-damping.mp4) |
| --- | --- |
| ![Watch the floor marks. The pilot stays centered.](media/gallery/01-direct-follow.gif) | ![The pilot brakes first. The camera catches up.](media/gallery/02-damping.gif) |
| Watch the floor marks. The pilot stays centered. | The pilot brakes first. The camera catches up. |

| [03 Dead Zone](skills/camera-techniques/references/follow.md#03-dead-zone) · [MP4](media/clips/03-dead-zone.mp4) | [04 Look-Ahead](skills/camera-techniques/references/follow.md#04-look-ahead) · [MP4](media/clips/04-look-ahead.mp4) |
| --- | --- |
| ![The frame moves only at the edges of the box.](media/gallery/03-dead-zone.gif) | ![Room opens ahead of each change of direction.](media/gallery/04-look-ahead.gif) |
| The frame moves only at the edges of the box. | Room opens ahead of each change of direction. |

</details>

<details>
<summary><strong>05–08 · Jumps and level boundaries</strong></summary>

| [05 Vertical Framing](skills/camera-techniques/references/follow.md#05-vertical-framing) · [MP4](media/clips/05-vertical-framing.mp4) | [06 Camera Bounds](skills/camera-techniques/references/follow.md#06-camera-bounds) · [MP4](media/clips/06-camera-bounds.mp4) |
| --- | --- |
| ![Small hops keep the ground still. Tall jumps lift the view.](media/gallery/05-vertical-framing.gif) | ![The view stops at the flags. The pilot keeps going.](media/gallery/06-camera-bounds.gif) |
| Small hops keep the ground still. Tall jumps lift the view. | The view stops at the flags. The pilot keeps going. |

| [07 Room Transitions](skills/camera-techniques/references/space.md#07-room-transitions) · [MP4](media/clips/07-room-transitions.mp4) | [08 Point of Interest](skills/camera-techniques/references/space.md#08-point-of-interest) · [MP4](media/clips/08-point-of-interest.mp4) |
| --- | --- |
| ![Cross the gate to reveal the next room.](media/gallery/07-room-transitions.gif) | ![The beacon draws the view away from the pilot.](media/gallery/08-point-of-interest.gif) |
| Cross the gate to reveal the next room. | The beacon draws the view away from the pilot. |

</details>

<details>
<summary><strong>09–12 · Routes and viewing angles</strong></summary>

| [09 Camera Rails](skills/camera-techniques/references/space.md#09-camera-rails) · [MP4](media/clips/09-camera-rails.mp4) | [10 Orbit & Recenter](skills/camera-techniques/references/orbit.md#10-orbit--recenter) · [MP4](media/clips/10-orbit-recenter.mp4) |
| --- | --- |
| ![Follow the curved track past the gates.](media/gallery/09-camera-rails.gif) | ![Look around the pilot, pause, then return.](media/gallery/10-orbit-recenter.gif) |
| Follow the curved track past the gates. | Look around the pilot, pause, then return. |

| [11 Shoulder Switch](skills/camera-techniques/references/orbit.md#11-shoulder-switch) · [MP4](media/clips/11-shoulder-switch.mp4) | [12 Target Framing](skills/camera-techniques/references/orbit.md#12-target-framing) · [MP4](media/clips/12-target-framing.mp4) |
| --- | --- |
| ![Swap sides to see around the barricade.](media/gallery/11-shoulder-switch.gif) | ![The view widens as the two cubes move apart.](media/gallery/12-target-framing.gif) |
| Swap sides to see around the barricade. | The view widens as the two cubes move apart. |

</details>

<details>
<summary><strong>13–16 · Obstacles and visibility</strong></summary>

| [13 Camera Collision](skills/camera-techniques/references/visibility.md#13-camera-collision) · [MP4](media/clips/13-camera-collision.mp4) | [14 Occlusion Handling](skills/camera-techniques/references/visibility.md#14-occlusion-handling) · [MP4](media/clips/14-occlusion-handling.mp4) |
| --- | --- |
| ![The boom retracts when the rear wall closes in.](media/gallery/13-camera-collision.gif) | ![The camera rises to see past the barrier.](media/gallery/14-occlusion-handling.gif) |
| The boom retracts when the rear wall closes in. | The camera rises to see past the barrier. |

| [15 Silhouette Reveal](skills/camera-techniques/references/visibility.md#15-silhouette-reveal) · [MP4](media/clips/15-silhouette-reveal.mp4) | [16 Obstacle Fading](skills/camera-techniques/references/visibility.md#16-obstacle-fading) · [MP4](media/clips/16-obstacle-fading.mp4) |
| --- | --- |
| ![The hidden part of the pilot stays outlined.](media/gallery/15-silhouette-reveal.gif) | ![The barrier fades while it blocks the pilot.](media/gallery/16-obstacle-fading.gif) |
| The hidden part of the pilot stays outlined. | The barrier fades while it blocks the pilot. |

</details>

<details>
<summary><strong>17–20 · Camera states and momentum</strong></summary>

| [17 State Blending](skills/camera-techniques/references/combat.md#17-state-blending) · [MP4](media/clips/17-state-blending.mp4) | [18 Lock-On Framing](skills/camera-techniques/references/combat.md#18-lock-on-framing) · [MP4](media/clips/18-lock-on-framing.mp4) |
| --- | --- |
| ![Watch distance and angle change with the task.](media/gallery/17-state-blending.gif) | ![The enemy holds center as the pilot circles.](media/gallery/18-lock-on-framing.gif) |
| Watch distance and angle change with the task. | The enemy holds center as the pilot circles. |

| [19 Speed-Based FOV](skills/camera-techniques/references/motion.md#19-speed-based-fov) · [MP4](media/clips/19-speed-based-fov.mp4) | [20 Landing Spring](skills/camera-techniques/references/motion.md#20-landing-spring) · [MP4](media/clips/20-landing-spring.mp4) |
| --- | --- |
| ![The lens widens as the floor marks speed up.](media/gallery/19-speed-based-fov.gif) | ![Watch the horizon dip and recover at contact.](media/gallery/20-landing-spring.gif) |
| The lens widens as the floor marks speed up. | Watch the horizon dip and recover at contact. |

</details>

<details>
<summary><strong>21–24 · Impacts and scrolling</strong></summary>

| [21 Directional Shake](skills/camera-techniques/references/motion.md#21-directional-shake) · [MP4](media/clips/21-directional-shake.mp4) | [22 Auto-Scrolling](skills/camera-techniques/references/space.md#22-auto-scrolling) · [MP4](media/clips/22-auto-scrolling.mp4) |
| --- | --- |
| ![Each hit kicks the frame along a different axis.](media/gallery/21-directional-shake.gif) | ![The world scrolls even while the pilot waits.](media/gallery/22-auto-scrolling.gif) |
| Each hit kicks the frame along a different axis. | The world scrolls even while the pilot waits. |

| [23 One-Way Scrolling](skills/camera-techniques/references/space.md#23-one-way-scrolling) · [MP4](media/clips/23-one-way-scrolling.mp4) | [24 Platform Snapping](skills/camera-techniques/references/space.md#24-platform-snapping) · [MP4](media/clips/24-platform-snapping.mp4) |
| --- | --- |
| ![Backtracking leaves the camera at its furthest point.](media/gallery/23-one-way-scrolling.gif) | ![Camera height changes only after each landing.](media/gallery/24-platform-snapping.gif) |
| Backtracking leaves the camera at its furthest point. | Camera height changes only after each landing. |

</details>

<details>
<summary><strong>25–28 · Player control and swinging</strong></summary>

| [25 Manual Peek](skills/camera-techniques/references/space.md#25-manual-peek) · [MP4](media/clips/25-manual-peek.mp4) | [26 Aim-Driven Framing](skills/camera-techniques/references/orbit.md#26-aim-driven-framing) · [MP4](media/clips/26-aim-driven-framing.mp4) |
| --- | --- |
| ![Look down over the edge while standing still.](media/gallery/25-manual-peek.gif) | ![Aim away from the direction of travel.](media/gallery/26-aim-driven-framing.gif) |
| Look down over the edge while standing still. | Aim away from the direction of travel. |

| [27 Gravity Alignment](skills/camera-techniques/references/orbit.md#27-gravity-alignment) · [MP4](media/clips/27-gravity-alignment.mp4) | [28 Swing Arc Framing](skills/camera-techniques/references/motion.md#28-swing-arc-framing) · [MP4](media/clips/28-swing-arc-framing.mp4) |
| --- | --- |
| ![The new gravity turns the horizon under the pilot.](media/gallery/27-gravity-alignment.gif) | ![Camera pitch follows the swing through the trough.](media/gallery/28-swing-arc-framing.gif) |
| The new gravity turns the horizon under the pilot. | Camera pitch follows the swing through the trough. |

</details>

<details>
<summary><strong>29–32 · Launches and changes of view</strong></summary>

| [29 Anticipation Pullback](skills/camera-techniques/references/motion.md#29-anticipation-pullback) · [MP4](media/clips/29-anticipation-pullback.mp4) | [30 Control Frame Preservation](skills/camera-techniques/references/orbit.md#30-control-frame-preservation) · [MP4](media/clips/30-control-frame-preservation.mp4) |
| --- | --- |
| ![Close in during the charge. Pull away at launch.](media/gallery/29-anticipation-pullback.gif) | ![Hold forward across the cut. The route stays straight.](media/gallery/30-control-frame-preservation.gif) |
| Close in during the charge. Pull away at launch. | Hold forward across the cut. The route stays straight. |

| [31 Pitch-Based Distance](skills/camera-techniques/references/orbit.md#31-pitch-based-distance) · [MP4](media/clips/31-pitch-based-distance.mp4) | [32 Best Shot Selection](skills/camera-techniques/references/visibility.md#32-best-shot-selection) · [MP4](media/clips/32-best-shot-selection.mp4) |
| --- | --- |
| ![Looking down pulls the camera out for more context.](media/gallery/31-pitch-based-distance.gif) | ![A blocked view hands off to a clearer angle.](media/gallery/32-best-shot-selection.gif) |
| Looking down pulls the camera out for more context. | A blocked view hands off to a clearer angle. |

</details>

<details>
<summary><strong>33–36 · Aim, navigation and co-op</strong></summary>

| [33 Aim Stabilization](skills/camera-techniques/references/combat.md#33-aim-stabilization) · [MP4](media/clips/33-aim-stabilization.mp4) | [34 Target Reacquisition](skills/camera-techniques/references/combat.md#34-target-reacquisition) · [MP4](media/clips/34-target-reacquisition.mp4) |
| --- | --- |
| ![The scenery shakes. The reticle stays on target.](media/gallery/33-aim-stabilization.gif) | ![When the first enemy drops, the next one takes focus.](media/gallery/34-target-reacquisition.gif) |
| The scenery shakes. The reticle stays on target. | When the first enemy drops, the next one takes focus. |

| [35 Navigation Assist](skills/camera-techniques/references/combat.md#35-navigation-assist) · [MP4](media/clips/35-navigation-assist.mp4) | [36 Dynamic Split Screen](skills/camera-techniques/references/combat.md#36-dynamic-split-screen) · [MP4](media/clips/36-dynamic-split-screen.mp4) |
| --- | --- |
| ![A navigation request turns the view toward the beacon.](media/gallery/35-navigation-assist.gif) | ![Separate the views, then reunite them on approach.](media/gallery/36-dynamic-split-screen.gif) |
| A navigation request turns the view toward the beacon. | Separate the views, then reunite them on approach. |

</details>

## Install

1. Copy [`skills/camera-techniques`](skills/camera-techniques) into `~/.codex/skills/` or the `skills` folder inside your custom `CODEX_HOME`.
2. Check that the installed path ends in `skills/camera-techniques/SKILL.md`.
3. Start a new Codex session and invoke `$camera-techniques`.

The skill works independently. The bundled HTML files run offline. See the [Overlook toolchain](drone/README.md) to rebuild the new examples.

## Try a prompt

> $camera-techniques My platformer camera bobs on small hops and hides the next ledge on long jumps. Compare 05 and 24 and give me a test route for each.

> $camera-techniques Build studies 20, 28 and 29 in a new Blender file. Show me which keys control the camera and which control the pilot.

## Edit in Blender

For **37–38**, open [Overlook.blend](examples/Overlook.blend). Switch scenes and press **Space** in camera view. Each scene runs for 900 frames at 60 fps. The camera and pilot have separate animation tracks. The WebGL recordings use atmospheric fog and fades. Blender Workbench uses baked colors and visibility keys.

For **01–36**, open the [original project](examples/Camera-Techniques.blend) in Blender 5.2.3 LTS. Choose a numbered scene and press **Space** in camera view. Each study runs for 300 frames at 50 fps. Frame 301 closes the loop outside playback.

**Player** holds the route. **PlayerMotion** controls compression, stretch and bank. Under **PlayerArt**, edit the two eyes, lids, brows and smile. In scene 28, inspect frames 1, 77, 151 and 227. If you change the pilot's height or tilt, update the cable attachment too.

To generate a fresh set of scenes, run the following from the repository root with an unused output filename.

```sh
blender -b --factory-startup -noaudio --python-exit-code 1 -P skills/camera-techniques/scripts/blender_gallery.py -- --ids 05,24,28 --output Studies.blend
blender -b --factory-startup -noaudio --python-exit-code 1 -P skills/camera-techniques/scripts/verify_gallery.py -- Studies.blend 05,24,28
```

[Blender guide](skills/camera-techniques/references/blender.md) · [Camera design foundations](skills/camera-techniques/references/foundations.md) · [Gameplay tests](skills/camera-techniques/references/validation.md)

## Verify the collection

Run these checks from the repository root. The first uses the Python standard library to check the catalog, links and embedded video files. The second opens the included project in a fresh Blender process to check framing, character motion and technique-specific behavior.

```sh
python tests/verify.py
blender -b --factory-startup -noaudio --python-exit-code 1 -P skills/camera-techniques/scripts/verify_gallery.py -- examples/Camera-Techniques.blend all
```

## Credits and license

[Daniel Davis’s camera study](https://www.linkedin.com/feed/update/urn:li:activity:7525649935401275392/) inspired the names and order of 01–21. Studies 22–38 extend that set. The first 36 were built in Blender. Overlook uses original procedural geometry and animation rendered in Three.js, with editable Blender companions. The demo includes the Three.js MIT license. Consult the [sources and limitations](skills/camera-techniques/references/sources.md) for design references.

[MIT License](LICENSE) · LordRasier
