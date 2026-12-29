# Sources and limits

## Visual evidence

[Daniel Davis, camera techniques](https://www.linkedin.com/feed/update/urn:li:activity:7525649935401275392/) supplies the names and order of 01–21. The public 3 × 7 GIF has 300 frames at 20 ms per frame. In zero-based source frames compare 60, 90 and 100 for follow versus lead, 30 for visibility strategies and 18, 63, 113 and 163 for state label changes. Its images do not reveal controller code or universal tuning values. The gallery uses original timing and the local Enemy Telegraphs cube artwork. No original GIF is bundled.

## Design and production

- [Itay Keren, Scroll Back](https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers) and [GDC slides](https://media.gdcvault.com/gdc2015/presentations/Keren_Itay_ScrollBack.pdf). 01–09, 22–27. Windows, manual look, pointer control, route direction, gravity, regions and platform references. [Kentaro Fukuchi, JumpLab](https://fukuchi.org/en/works/jumplab/settings-camera-platformSnapping.html) isolates 24.
- [Mark Haigh-Hutchinson, Fundamentals of Real-Time Camera Design](https://media.gdcvault.com/gdc05/slides/GD_Haigh-Hutchinson_FundamentalsReal-TimeCameraDesign2.pdf). 13–16 and 30. Visibility and preserving input orientation across cuts, especially section 7.
- [Daedalic, Six Ingredients for a Dynamic Third Person Camera](https://www.unrealengine.com/tech-blog/six-ingredients-for-a-dynamic-third-person-camera). 10, 13, 17 and 31. Examples of modifier ordering, manual override and distance curves from a prototype.
- [Doug Sheahan, Insomniac Games](https://media.gdcvault.com/gdc2019/presentations/Sheahan_Doug_ConcreteJungleGym.pdf#page=178). 19, 28 and 29. Pages 178–192 describe swing pitch, screen position, speed and anticipatory distance.
- [God of War Ragnarök accessibility](https://www.playstation.com/en-us/games/god-of-war-ragnarok/accessibility/). 18, 34 and 35. Different lock policies, reacquisition and navigation requests. [Xbox XAG 117](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117) covers motion settings. [Burelli and Yannakakis](https://yannakakis.net/wp-content/uploads/2015/02/J30.pdf) evaluated adaptation in one platform game. Preferences vary.

## Implementation examples

- Godot [spring arm and camera shape](https://docs.godotengine.org/en/stable/tutorials/3d/spring_arm.html) for 13. The [dynamic split-screen demo](https://godotengine.org/asset-library/asset/2806) for 36 supports arbitrary seam angles.
- Unity [Position Composer](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachinePositionComposer.html), [Orbital Follow](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineOrbitalFollow.html), [Third Person Follow](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineThirdPersonFollow.html) and [Group Framing](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineGroupFraming.html) for 01–04 and 10–12.
- Unity [Decollider](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineDecollider.html), [Deoccluder](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineDeoccluder.html), [URP silhouette example](https://docs.unity.com/en-us/engine/6000.6/manual/render-pipelines/universal-render-pipeline/customizing-urp/urp-renderer-feature/how-to-custom-effect-render-objects), [ClearShot](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineClearShot.html) and [Third Person Aim](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineThirdPersonAim.html) for 13–15, 32 and 33.
- [Cinemachine Impulse Source](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineImpulseSource.html) supports shaped directional impulses. The contact timing and spring parameters for 20–21 are authored examples.

Technique titles are labels for this collection. References support the behavior or engineering decision. They do not validate each illustrative value, animation or test. The included license covers the reused series artwork and helper code. Third-party references remain separate.

## Rig extensions

[Unreal first-person rendering](https://dev.epicgames.com/documentation/en-us/unreal-engine/first-person-rendering) covers local and world geometry. [Cinemachine blends](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineBlending.html) describes camera pairs, curves and durations. [Xbox guideline 117](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117) informs comfort controls. The interruption and fallback policies in 37–38 are design guidance.
