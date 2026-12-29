# Blender studies

## Character continuity

Every LordRasier skill page featuring the pilot uses the same gray cube. Include this requirement and the asset path in each brief, including isolated tests. Reuse the PlayerArt hierarchy from a gallery scene, or generate it with the installed [gallery script](../scripts/blender_gallery.py) using study 28. For other engines, export this geometry and palette. Match front, side and rear views at rest before animating.

Keep the beveled hull, visor, lime face, three roof stripes, front vents, plain sides and plain back. Animate gaze, brows, lids, smile, lean and compression with the existing controls. Keep equipment separate. Check thumbnails, GIFs, videos and editable sources against the same reference. This convention governs the example series. Preserve the developer's own character in their game.

## Generate the studies

Run from the skill folder using Blender 5.2.3 LTS or a compatible build. Use the local executable path if needed. Each command starts an independent process. No network, pip packages or script auto-run are required. Never run the startup reset in a live file. The generator checks for background mode, a clean unsaved scene, distinct IDs and a new .blend path.

```sh
blender -b --factory-startup -noaudio --python-exit-code 1 -P scripts/blender_gallery.py -- --output "/absolute/path/Cameras.blend"
blender -b --factory-startup -noaudio --python-exit-code 1 -P scripts/verify_gallery.py -- "/absolute/path/Cameras.blend" all
```

Replace the final arguments as follows to build and verify a subset. Use a single number to isolate one study. The first requested scene opens by default. The selector uses the stable IDs.

```sh
blender -b --factory-startup -noaudio --python-exit-code 1 -P scripts/blender_gallery.py -- --ids 05,24 --output "/absolute/path/Jumps.blend"
blender -b --factory-startup -noaudio --python-exit-code 1 -P scripts/verify_gallery.py -- "/absolute/path/Jumps.blend" 05,24
```

Choose a numbered scene. Use camera view and Space. Each has 300 playable frames at 50 fps, plus the matching endpoint at 301. Open the Study guide text block for the cues. Each scene has its own objects. The deck, player root, camera pose and lens are editable. The target empty records the authored look point. The camera uses baked rotation, so moving the empty alone does not retarget the camera. Root motion is on Player. Motion owns compression and orientation changes. The 2D examples use orthographic cameras and the 3D examples use perspective.

## Editing the pilot

Keep the camera and Player path fixed when comparing two framing techniques. Animate the hull on PlayerMotion. Compress it as it prepares to jump, stretch it during the push, then compress it briefly on contact. Let the eyes lead a change of direction. Use an occasional wink during a pause so the camera cue stays readable.

Under PlayerArt, each Eye and Lid pair trades its open rectangle for a curved lid. Each Brow can tilt and lift independently. Animate Smile at the same time as the lids to keep a joyous expression readable at thumbnail size. All channels use ordinary keyframes. The generator separates body movement in `performance` from expression timing in `expression`.

For study 28, inspect frames 1, 77, 151 and 227. The pilot smiles with closed eyes at the first apex, stretches through the low point and winks at the opposite apex. The Pendulum keys follow the roof. Regenerate these keys if you change the swing, bank or height. In study 36 the two pilots have independent facial controls.

## Rendering and checks

Render a few frames to a new output prefix.

```sh
blender -b --factory-startup -noaudio "/absolute/path/Cameras.blend" -S "05 | Vertical Framing" -o "/absolute/path/test_####" -F PNG -f 13,66,114
```

For 25 fps previews use every other frame from 1 through 299 at 25 fps. Keep the viewport at 4:3. Use Workbench, flat material color and Standard. The dark pilot, lime eyes and roof slashes, red opponents, navy header, alpine lake, registration grid and contact shadows follow the Enemy Telegraphs series. Geometry includes baked title lettering. Arial Bold and Consolas Bold are used where available, otherwise Blender falls back to its built-in typeface.

These are deterministic demonstrations. The planner insets, screen-space reveal (15), slatted coverage fade (16), control behavior (30), choice of view (32), target selection and moving halves of 36 illustrate results with keyframes. They do not implement a game engine, two independent render buffers or a real depth shader. The progress line and explicit RESET portions indicate the playback cycle. Use [validation](validation.md) on the target game separately.

The verifier reopens the generated study, checks the numbered cameras, the projected pilot envelope on all 301 samples and technique-specific behaviors. It also checks the blink, gaze, body motion, expression seam and the swing attachment. It is intended for unmodified studies. After changing an example, adapt its expected motion and sample frames.
