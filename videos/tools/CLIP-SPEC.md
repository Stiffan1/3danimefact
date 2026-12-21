# CLIP-SPEC (every reel follows this)

## Page contract
- One HTML page per reel: **1080x1920**, devicePixelRatio 1, `window.DURATION = 30.0`.
- `window.seek(t)` draws the exact frame for time t. It is a pure function of t, so any order works. No state is carried between calls.
- Optionally set `window.ready` to a Promise that resolves once fonts and assets are loaded.
- **Seeded random only**: mulberry32 with a fixed seed. Generate all random layouts at load time and never call Math.random.
- **No clocks**: no Date.now, performance.now, requestAnimationFrame loops, setTimeout/setInterval, CSS animations, THREE.Clock or video playback.
- three.js: `preserveDrawingBuffer:true`, and call `renderer.render()` inside seek. Load it with an import map to `./node_modules/three/build/three.module.js` (`npm i three@0.170`). The page must be served over http, which clip_render.mjs does.
- Captions are HTML overlays: big Archivo Black with a dark stroke and 1-3 words each, placed inside the safe area (top 160-700 px for titles, x 200-880 for tags).

## Workflow (stills first)
1. `vo_kokoro.py` writes voice.wav and timings.json. Read the line start times, then time the scenes to them (a visual change every 3-4 s).
2. `node clip_render.mjs --stills 0.5,2.5,...` renders 10 stills; build a contact sheet and look at it. Fix and repeat until it passes.
3. `node clip_render.mjs` renders 900 JPEG frames at 30 fps (about 4 min with swiftshader on 2 cores).
4. `mix_train.py` is warm_mix.py with per-video SFX cues (music *0.42, high-pass 130, SFX *0.45).
5. ffmpeg: frames + mix, H.264 yuv420p 1300k, AAC 48k stereo, loudnorm -15.

## Style rotation (the 10 looks; swap the bracketed subject; never the same look twice in a row; log the look)
| # | Look | Engine | Template prompt |
|---|---|---|---|
| 1 | 3D Low-Poly | three.js | a low-poly [SCENE] at dusk, flat shading, a steam train on a trestle (template: templates/threejs_lowpoly_train.html) |
| 2 | Toon Puppets | Canvas | a cut-out toon puppet doing [ACTION] in [PLACE], bold outlines |
| 3 | Battle 3D | three.js | hundreds of tiny [UNITS] from high up, a serif clock (avoid weapons and violence: use crowds, animals or ants) |
| 4 | Stick Figures | Canvas | thin hand-drawn stick figures [DOING X], a jaw drops, small sway |
| 5 | Flat Glow | SVG | a flat vector [CHARACTER], then golden rays burst and they beam |
| 6 | HD-2D Pixel | three.js | pixel sprites in a 3D diorama of [PLACE], steam, bloom, tilt-shift blur |
| 7 | 3D Map | three.js | a pale tilted 3D relief map of [TRIP], a red route drawing on |
| 8 | Glossy Space | Canvas | violet space, a glow line with rays, [PLANET] in front, a rocket |
| 9 | Sketchbook | Canvas | ink and pastel on cream paper, [SUBJECT], a turning beam, notes |
| 10 | Cutaway | three.js/Canvas | studio close-up of the mechanism with labelled parts (like the wheelset in the train template) |
