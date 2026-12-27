# Evidence before delivery

For a game change capture the same input replay with the old and new camera. Select the relevant rows. For each, record the worst time or frame, the expected rule, the measured result and remaining limitations.

- **Timing**. Test fixed and variable frame steps, physics interpolation on and off where supported, pause, resume, respawn, instant reversal and a dropped frame. Compare settling in seconds.
- **Composition**. Test supported aspect ratios, UI safe areas, maximum lead, zoom and shake at a boundary. Record minimum signed margin over projected corners. Positive means inside.
- **Occlusion**. Independently measure time inside geometry, time without line of sight, visibility fraction and number of angle switches. Test corners, stair rails, narrow doors and moving obstructions.
- **Intent**. Interrupt every automatic return using look input. Test a held direction across a cut, loss of target during aim and reacquisition after manual cancel.
- **Comfort**. Offer control of automatic rotation and secondary motion where feasible. Compare fixed FOV, disabled shake and no forced roll. Ensure essential information remains available. Provide pause or still views for motion-heavy previews.
- **Co-op**. Cross, separate, hover near the split threshold and reunite. Check that labels and input assignments stay attached to the right player. Test both rendering cost and seam stability.
- **Blender**. Reopen saved files, sample the first, peak and return frames plus the frame beyond the loop. Check actual projected corners against the header and footer, contact shadows, named actions and any intentional cuts. Match expected still-camera examples by measuring the moving occluder. Render sample frames to check fonts and occlusion visually. A rendered lesson demonstrates a behavior, not a running controller.
