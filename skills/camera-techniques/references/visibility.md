# Visibility and obstruction

[Study map](study.md) · [Math and diagnostic guide](foundations.md) · [Evidence](sources.md)

## 13 Camera Collision

Resolve initial overlap. Sweep near-plane volume on camera mask from pivot to boom end. Clamp arm to hit distance minus clearance immediately. Ease return within current limit. Inset shows wall, pilot and tip.

**Check** Back into corner, slide along it, widen lens and close a door. Check all near corners.

## 14 Occlusion Handling

Sample multiple target points independently of rig clearance. Rank legal lateral/elevated poses by visible fraction, travel cost, framing error and continuity. Require sustained obstruction before switching. Yield to manual look and sweep winner per #13.

**Check** Cross pillar and thin pole. Count invisible frames and reversals. Compare elevation with #15–16.

## 15 Silhouette Reveal

Use scene depth to isolate occluded fragments on eligible meshes. Outline, stencil or fill in a second pass. Exclude self-occlusion and unauthorized information. Test contrast and pattern on actual background.

**Check** Cover half the actor, overlap limbs then clear wall. Mask must vanish. Study illustrates overlap.

## 16 Obstacle Fading

Collect blockers along camera-to-subject segments. Per view ramp opacity or use stable dithering via local overrides. Restore once last dependent subject clears. Preserve collision and gameplay sight rules. Check depth and shadows.

**Check** Remove two stacked walls in both orders. Both regain baseline. Workbench uses horizontal strips.

## 32 Best Shot Selection

Reject illegal volumes. Score authored angles by visibility, screen margins and composition. Require a winning margin and dwell time. Hold a minimum duration unless totally blocked. Preserve controls and space through #38.

**Check** Block A, hover at tie and clear. Count switches. Study uses scripted cuts to B and back.
