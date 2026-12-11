# The style catalogue

30 styles, grouped by family. Every style names the hub skills it runs on. Styles marked **orchestra variant** live inside a style orchestra in `styles/`. Styles marked **skill-led** are driven by one named skill in `skills/`, with the conductor adding captions and checks. Styles marked **new** have their own file in `styles/variants/`.

## Camera and era looks

1. **GTA Loading Screen** (new) - your subject as a painted game loading-screen portrait: bold outlines, saturated colour, sunset gradient panels, then the video opens with a game HUD: minimap, wanted stars, "MISSION PASSED" card.
2. **GTA Cinematic** (new) - trailer grammar: drone dive opener, low tracking shots, a chase rhythm of one shot every 3 seconds, slow-motion hard stop at the end. Teal and pink neon, wet asphalt reflections.
3. **Old School Camcorder** (skill-led: camcorder-hud, retro-footage-looks) - early-2000s DV home video: timestamp, autofocus hunting, handheld shake, exposure pumping, nothing in frame from after the era.
4. **90s VHS** (skill-led: retro-footage-looks) - tracking lines, chromatic aberration, colour bleed, date stamp in the corner, Handycam softness.
5. **Y2K Digicam** (skill-led: grainy-gradient-scenes, footage-bloom) - direct flash look, hard shadows, blown highlights, candid party energy.
6. **Disposable Film** (skill-led: grainy-gradient-scenes) - warm amber 35mm grain, flash falloff, holiday-snap framing.
7. **Claymation / Stop Motion** (skill-led: stop-motion-intro) - handmade miniature feel, stepped frame movement, fingerprint texture.
8. **PS2 Retro 3D** (generation-led) - low-poly geometry, bilinear textures, fog. A generation style: the style file carries the full generation prompt spec.
9. **Anime Cel** (generation-led) - ink linework, flat cel shading, painted skies. Generation prompt spec in the style file.
10. **Frutiger Aero** (skill-led: shader-backgrounds, tella-ui-parallax) - mid-2000s glossy aqua glass, sky gradients, water bokeh, optimistic tech.

## Text and type

11. **Popping Text** (orchestra variant, viral-shorts) - word-by-word exploding captions, key word highlighted, numbers as callouts.
12. **Agent Demo** (orchestra variant, viral-shorts) - split screen, demo on top, presenter below, proof chain. The hub benchmark style.
13. **Karaoke Pop** (skill-led: tella-kinetic-type) - captions that fill with colour as each word is sung or spoken.
14. **Manifesto** (skill-led: manifesto-type-sequence) - big statements, one per screen, building an argument in type alone.
15. **Full-Frame Titles** (skill-led: full-frame-titles) - the title IS the shot: huge type over or instead of footage.
16. **Word Tunnel** (skill-led: word-tunnel) - flying through a tunnel of the key words.
17. **Typewriter HUD** (skill-led: tella-kinetic-type, camcorder-hud) - typed terminal or field-notes text, cursor blinking, lines appearing as if logged live.
18. **Dramatic Quote** (skill-led: dramatic-quote, projector-quote) - one quote, cinematic light, nothing else competing.
19. **Minimal Statements** (skill-led: minimal-statements) - calm editorial type, lots of air, the teacher-safe option.

## Motion and transitions

20. **Glitch** (skill-led: glitch-transitions, glitch-title-reveal) - RGB split, data moshing, digital tear transitions.
21. **Infinite Zoom** (skill-led: droste-zoom, zoom-blur) - the Droste dive: zooming into a frame inside the frame, forever.
22. **Kaleidoscope** (skill-led: kaleidoscope) - mirrored geometry pulses for music and abstract moments.
23. **Photo Swarm** (skill-led: photo-swarm) - dozens of stills flying in to build a wall or a shape.
24. **Beat Sync** (new) - every cut lands on the music beat, speed ramps into the drops, slow motion on the dramatic line.
25. **Hard Hit and Whip** (skill-led: hard-hit-transition, tella-transitions) - whip pans and impact cuts, motion blur carrying the eye.
26. **Light Leaks and Bloom** (skill-led: light-leak-transitions, footage-bloom) - film burn edges, glowing highlights, dreamy joins.

## Formats and teaching

27. **Wrong / Right Split** (new) - the mistake and the fix in the same frame, red cross and green tick. The single most teacher-friendly format on this list.
28. **Before / After Reveal** (skill-led: versus-card, tella-transitions) - suspense first, the reveal delayed, slider or wipe finish.
29. **Audiogram** (skill-led: audiogram, ascii-waveform, terrain-sound-visualizer) - podcast and voice clips as moving waveform art with captions.
30. **Exploded Teardown** (skill-led: exploded-teardown) - a product, diagram, or idea taken apart layer by layer, each layer labelled.
31. **Route Map** (skill-led: route-map, country-highlight) - journeys and geography animated on a map, places lighting up in story order.
32. **Screenshot Wall / Code Walkthrough** (skill-led: screenshot-wall, code-walkthrough) - many screens at once, or one screen walked through line by line.
33. **Chalkboard Classroom** (new) - hand-drawn chalk look for lessons: the board fills as you teach, diagrams sketched in chalk, calm pace.

## Built-in expansion skills (added December 2026)

34. **Preset Stacks** (skill: preset-stacks) - chainable effects: one depth layer, one type style, one data layer, one finish, in a fixed order, with named stacks like Agent Demo, Teacher, Hype, Documentary.
35. **Depth Cutout** (skill: depth-cutout) - text and icons behind the speaker: spotlight text, orbiting icons, shoutout rain.
36. **Camera Move Library** (skill: camera-move-library) - eight named moves, each with its job and its never-when.
37. **Beat Map** (skill: beat-map) - automatic beat, accent, and drop detection, so Beat Sync needs no manual tapping.
38. **Caption Presets** (skill: caption-presets) - karaoke pop, kinetic bounce, kinetic zoom, pastel word, typewriter HUD, spotlight word, all locked to word timestamps.
39. **Exemplar to Style** (skill: exemplar-to-style) - measure any clip you love and turn its construction into a new hub style.
40. **Trend Watcher** (skill: trend-watcher) - scan what is rising, draft new styles with sources, promote only the ones approved.
41. **Era Packs** (style: era-packs) - PS2, anime cel, Frutiger Aero, and claymation as locked generation prompt specs.
42. **Format Factory** (style: format-factory) - tier lists, levels, rankings, paid vs free, before/after/diagram, out of 10.
43. **Loop and Sound** (style: loop-and-sound-style) - seamless loops, reactive audiograms, trending sound templates.

## The production layer

Under every style sits the production layer, the numbers that make output accurate instead of approximate: word-align and transcript-fix (transcription law), cut-rules, speaker-labels, reframe-vertical, caption-qa, style-pack, title-templates, motion-system (easing values and keyframe templates), grade-presets, sfx-kit, loudness-standard, export-presets, frame-grid-qa, and project-skeleton. The conductor installs them with every job. They are listed in the manifest under `production_layer`.

## Sources for this catalogue

Trending looks checked December 2026: the GTA VI poster and cinematic filters, Y2K digicam, 90s VHS, PS2 retro 3D, Frutiger Aero, claymation, anime cel and disposable film playbook at SwiftXEO (swiftxeo.com/docs/prompting/filters-and-aesthetics); the early-2000s camcorder vlog technique breakdown at top5apps.ai; GTA trailer shot grammar at dunduntoken.com; the 71 viral formats research at gimmethesauce.com (wrong/right at 78.3M views on its example); beat sync, speed ramping and transition trends at aaryaedits.com.
