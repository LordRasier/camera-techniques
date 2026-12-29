# Speed and impact

[Study map](study.md) · [Math and diagnostic guide](foundations.md) · [Evidence](sources.md)

## 19 Speed-Based FOV

Map filtered horizontal speed through a bounded curve. Rate-limit field angle then derive focal length from sensor. Keep boom independent, preserve user resting lens, allow reduction or disable. Avoid stacking #17.

**Check** Compare fixed and varying FOV on identical lanes. Check cube scale and peripheral clipping under braking.

## 20 Landing Spring

On confirmed airborne→ground contact drive a damped vertical spring once from downward speed. Bound near-floor displacement, ignore stairs/jitter, allow zero gain. Keep follow and collision timing independent. Clear spring velocity on warp.

**Check** Compare horizon and contact on short, repeated and low-ceiling landings. Require zero drift.

## 21 Directional Shake

Project push or reaction onto camera right/up. Sum signed decaying impulses under a cap. Separate gameplay aim. Offer independent translation and rotation gains.

**Check** Hit from opposite sides. Check return to rest and source readability with shake off.

## 28 Swing Arc Framing

Track continuous swing phase or tangent. Shape pitch separately from vertical player placement. Flatten pitch near trough, bound roll and keep release and landing visible. Blend from displayed pose on early release.

**Check** Inspect both ends and bottom. Keep cable attached and pilot framed. Interrupt near apex.

## 29 Anticipation Pullback

Use action clock to shorten boom during charge then briefly extend on release and settle at fixed lens. Limit approach by near plane and retreat by #13. Cancel to rest without kick.

**Check** Contrast #19. Verify anticipation precedes movement. Abort and launch against wall.
