# Overlook

These studies use a single 15-second clock. They share the pilot, aircraft, pier, leap arcs and relay timing. Study 37 starts in the pilot's eyes after a short introduction. Study 38 stays over the right shoulder. Both end the ascent at the same live drone lens.

| Seconds | Blender frame | Look for |
| --- | --- | --- |
| 0.00 | 1 | The eyes glance toward the route before the pilot turns. |
| 3.15 | 190 | At the apex, compare the level eye view to the shell's roll. |
| 3.67 | 221 | The hull compresses on contact and springs back. |
| 5.20 | 313 | The drone leads the eye up from the blocked span. |
| 7.83 | 471 | Compare the gold relay on the left with the dead end on the right. |
| 9.32 | 560 | The pilot is already moving when the return starts. |
| 11.13 | 669 | The pilot grabs the relay and banks around the bend. |
| 15.00 | 901 | The closing key matches frame 1. Playback ends at frame 900. |

## Controls

Open [Overlook](../demo/overlook.html) locally. The two sequence buttons select the recorded camera designs. The chapter buttons pause at specific moments. Drag the timeline or click the image to resume playback. The camera overrides work while paused. Switch to **Drone** and interrupt it with **Shoulder** to inspect a continuous handoff. Select **Sequence** to release the override. A system preference for reduced motion starts the demo paused.

The route is scripted. The viewer provides live camera overrides and a fixed flight target. It has no player steering or general collision solver. For arbitrary levels, use the [rig recipes](../skills/camera-techniques/references/rigs.md) to plan clearance, view ownership and interruption behavior.

## Shared pilot

Include this instruction in every brief for a skill page featuring the pilot.

> Use the original gray PlayerArt cube. Preserve its silhouette, face, roof marks, vents, palette and plain sides and rear. Express the action through the existing animation controls. Compare the model from several angles against the [reference sheet](../media/player-reference.png) before rendering.

The source in [Camera-Techniques.blend](../examples/Camera-Techniques.blend) is **28_PlayerArt**. All 36 original studies share these 13 parts. [player.py](player.py) extracts the same triangles and material colors into [player.json](player.json), converting from Z-up to Y-up. The WebGL scene applies one uniform conversion factor to the original proportions. The two editable companion scenes contain the same triangles and colors. Run the extractor without `--write` to check the source. Use `--write` only when intentionally rebuilding from the original.

## Editing

In [Overlook.blend](../examples/Overlook.blend), choose scene 37 or 38. Objects 01–03 control travel, suspension and gaze. Items 04–05 control the aircraft and optical gimbal. The animated perspective camera is 06. The two scenes share mesh data. Workbench uses baked surface colors and keyed visibility near the lens. The WebGL originals include fog, transparent rotor discs and fading hulls.

For procedural edits, change [motion.cjs](motion.cjs) for timing, [pilot.cjs](pilot.cjs) for expressions and body motion, [actors.cjs](actors.cjs) for the drone, [route.cjs](route.cjs) for bridge geometry and [alpine.cjs](alpine.cjs) for surroundings. [lab.cjs](lab.cjs) handles interactive transitions. [film.cjs](film.cjs) adds titles outside the playfield.

## Rebuild from the repository root

The included files are ready to open. Rebuilding uses Node 24, Three.js 0.180.0, esbuild 0.25.12, Playwright 1.62.1, Chrome, Python 3.11+, FFmpeg with libx264 and Blender 5.2.3. Install the Node dependencies under this folder using your normal package manager. The tests and render scripts use local files. The following commands replace the generated HTML, MP4 and GIF files. Choose a new Blender filename on each run.

```sh
blender -b --factory-startup --disable-autoexec examples/Camera-Techniques.blend --python-exit-code 1 -P drone/player.py --
node drone/pilot.test.cjs
node drone/reference.cjs
node drone/test.cjs
node drone/build.cjs
node drone/record.cjs
python drone/previews.py
python drone/compare.py
python drone/gallery.py
python tests/verify.py
node drone/browser.test.cjs
node drone/export.cjs overlook.json
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P drone/blender.py -- overlook.json Overlook-new.blend
blender -b --disable-autoexec Overlook-new.blend --python-exit-code 1 -P drone/verify_blender.py
```

The MP4s sample 900 distinct times per study at 60 Hz. [compare.py](compare.py) places both complete shots side by side in the [15-second comparison](../media/Camera-Overlook-Compare.mp4). It builds the [README preview](../media/overlook-preview.gif) from the first 8.4 seconds of that same video, using FFmpeg with drawtext and a local bold font. Run `python drone/compare.py --preview-only` to keep the master. The two individual GIFs show separate excerpts at 20 fps. Use the [comparison player](../demo/index.html) for synchronized playback.
