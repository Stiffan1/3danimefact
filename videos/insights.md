# Insights (updated by daily run; low confidence until 3+ posts support a rule)
## Performance (Windsor, read 2026-12-21; 5 posts from 2026-12-19)
- Views: alligator 1415 (skip 37%, avg watch 13.1 s), octopus 1194 (35%, 10.1 s), owl 193 (57%, 9.4 s), honey 188 (44%, 10.4 s), Rupert's drop 140 (32%, 13.0 s). Saves and shares 0 on all.
- [medium] The first 2 posts of the day got 6-10x the reach of the 3 later same-day posts: post at most 2 reels a day, spaced 10+ h apart (the twice-a-day schedule is the cap).
- [medium] Read 2026-12-22 12:58 IST (>24 h): flamingo what-if 1604 views/33% skip/13.8 s, buffalo what-if 1496/34%/11.7 s, Venus 1333/41%/13.3 s, train low-poly 615/56%/7.8 s. Animal and space reels (8 posts) reach 1000-1600; tech/history/landmark reels lag. Lean on animals, space and what-if comparisons; test other categories at most every 3rd post.
- [medium] Read 2026-12-22 19:05 IST: Oxford (>24 h) 181 views/47% skip; Eiffel (16 h) 155/42%; heartbeats ladder (12 h) 1675 views/37% skip/14.5 s avg watch, 2 saves, 1 share = best so far. Heartbeats was posted 4.6 h after Eiffel and still won, so topic beats posting slot: animal/space 1000-1700 views (9 posts), history/landmark/tech 155-631 (4 posts).
- [low] Number-comparison ladders with a running counter (heartbeats, Venus race bars) get the longest watch time (13-14.5 s) and the first saves/shares. 2026-12-22 19:01 test: Jupiter vs all planets on a balance scale with a live score chip (vidIQ outlier: same premise 2.1M views, 673x median).
- [low] vidIQ outlier 2026-12-22: peek.a.bit animal heart-rate stack (shrew 960 BPM) hit 16.6M views (546x median). Stacked number-comparison ladders of animals are breaking out now; first test 2026-12-22 heartbeats reel (flat glow look).
- [low] Owl (music box + am_adam) had the worst skip rate (57%); warm-pad posts skip 32-44%. Keep the warm-pad audio rules.
- [low] Avg watch is only 9-13 s of 30 s: hook needs the full claim on screen at frame 0 (title + character), and a visual change every 3-4 s.
- [low] Winning captions were one short punchy line + hashtags; long explainer captions did no better. Keep captions to the hook line.
- No shares/saves yet: try a 'surprising comparison' topic people send to friends (Venus day>year, 2026-12-21, is the first test).
- [low] Niche outliers (vidIQ, Dec 2026): animal/space/physics facts as fast 2D/3D animation with bold on-screen title in first 3 s and immediate music (synth-pop, bouncy, nature-doc ambient). Counting/comparison and "what if" hypotheticals break out most.
- [low] Trending TikTok niche sound: nature-documentary ambient loop. Planned A/B: synth-pop vs ambient vs ukulele, compare reach/skip rate once 24h+ data exists.
- Tech: export audio AAC 48 kHz stereo, loudnorm -14 LUFS. 24 kHz mono audio made Instagram reject the file (container ERROR). Rename file if re-pushing (raw.githubusercontent caches ~5 min). Pull --rebase before push (parallel runs).

## Instagram monetisation rules (from Meta policy, always follow)
- Never use: engagement bait in captions or video (no "like/comment/follow/share to...", no polls, no "comment X").
- Keep real motion in every frame; never static images, slideshows or text-over-image montages. Captions are fine only on top of animated scenes.
- Never make a 30 s video that repeats the same segment (no loops).
- Avoid topics that touch: infestation, infections, bodily fluids/blood close-ups, medical procedures, decay, wounds, injury/death/illness, drugs, crime, politics, religion, race, gender. Prefer animals, space, physics, chemistry, nature, body facts without gore (e.g. hearts and bones ok, blood and bites avoid).
- No profanity or slurs, voice or text.
- Original only: every video must be made by us with its own script, voice and animation; no clips or music from other creators. Keep the AI label on.
- Facts must be true and checkable; no medical claims.
- Vary format, topic and music so posts do not look mass-produced.

- [low] Reference format from Ayu (doctorhaw 'Can cows make red milk?', ~3M likes): 20 s absurd 'what if X ate only Y' question as hook, fake-serious composition cutaway (container filling with labelled layers), 1-2 word captions, absurd-logic punchline. Tested 2026-12-21 with flamingo/blueberries; avoid its weapon joke (monetisation).

## Audio rules (Ayu, 2026-12-19: alligator audio = good; owl, drop, honey = bad. Always follow; overrides "strong music" wording anywhere)
- Style = the alligator video: soft warm ambient bed (sine/triangle pad chords, slow attack/release, a few gentle plucked notes), steady under the whole video. NO chiptune/saw/square synths, NO music box, NO lo-fi or heavy drums, NO boomy kick/bass.
- Tone check by measurement (ffmpeg -> numpy FFT of final mix): most energy 120 Hz-1 kHz, sub <120 Hz under about 15%, >4 kHz under about 1.5%. Low-pass music about 2.8 kHz, high-pass about 90 Hz; light ducking (about -3 dB) under voice.
- SFX: few and gentle only: soft sine thumps, low-passed whooshes and puffs, small glass chimes. No raw white-noise bursts.
- Voice: clear and in front; rotate Kokoro voices (log which), tested good: af_heart. Speed about 1.1.
- Master: AAC 48 kHz stereo 128k, about -15 LUFS, peak -1.5 dB. ffmpeg loudnorm overshot peaks; instead gain to -15 LUFS with pyloudnorm + soft tanh limiter in Python, then encode without loudnorm (2026-12-22: -15.0 LUFS, TP -1.3). Measure pyloudnorm on the STEREO array: dual-mono reads 3 dB louder than mono (mono-measured -15 came out -12.1 in ffmpeg). Limiter ceiling 0.72 gives TP about -1.9 after AAC (0.84 overshot to -0.4). Template: tools/templates/mix_jupiter.py.
- Template: videos/tools/warm_mix.py (reads voice.wav + timings.json, writes the mix; edit the SFX cue lines per video).
- Fixed and reposted with this style: Prince Rupert's drop and honey.

## Topic freedom (Ayu: do not stick to science only; this overrides "science" in any task prompt)
- Any broad "facts and explainers" topic is allowed: animals, space, history trivia, psychology of everyday habits, food, money basics, tech, travel and geography, sports trivia without real athletes, life hacks, funny "why does this happen" questions, mini stories.
- Rotate categories so posts do not look the same; log the category. Test what works and let the stats decide.
- Still follow the monetisation rules above (no politics, religion, medical claims, gore, real people or news) and keep facts true.
- Keep the corny-joke punchline style unless the stats say another ending works better.

## Tooling notes
- Voice: pip kokoro needs huggingface.co (blocked). Use kokoro-onnx (pip) with model files from GitHub: github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/{kokoro-v1.0.onnx,voices-v1.0.bin}. Template /home/claude/venus (vo.py, venus.html, render.js, mix.py).
- Male Kokoro voices (am_michael) push sub >15% and >4k over 1.5%: on the voice use a 4th-order 135 Hz high-pass, and on the full mix a 2nd-order 100 Hz high-pass plus a 4.2 kHz low-pass (scipy butter + sosfilt). Passed at sub 5.8%, >4k 0.6%.
- Mix gain that measured right (2026-12-21): music *0.42, music high-pass 130 Hz, SFX *0.45 -> full-mix sub 4.5%, >4k 0.7%, -15.3 LUFS. Old *0.8 was too loud.
- vidIQ: call vidiq_daily_credits_claim first (+20 free per UTC day), then one 5-credit outlier search keeps the 20 reserve. Renewal 2027-01-19.
- vidIQ music/SFX files cannot be downloaded in the sandbox (mcp.vidiq.com and storage.googleapis.com are blocked), so skip vidIQ audio tools and use videos/tools/warm_mix.py (warm pad style above; the old lo-fi honey mix is retired). Templates: /home/claude/honey (honey.html, vo.py, mix.py), /home/claude/owl. Rebuild from this description if the folders are gone: 1080x1920 canvas scene driven by seek(t), Playwright render at 30 fps, Kokoro voice lines, numpy mix, ffmpeg at 1300k.
- Audio check by measurement: voice rms about 0.18 to 0.2, music under voice about 0.04 to 0.06, SFX about 0.05 to 0.1, no clipping.

## Humour rules (Ayu, 2026-12-21; reference: 3D toast reel with ~604K likes that ends on the buttered-cat joke)
- Every reel must be funny, not only informative. Structure: hook claim (0-2 s) -> 3-4 quick fact beats -> last 5-7 s = an ABSURD "logical" extension of the fact, shown literally on screen (e.g. cats land on feet + toast lands butter-down -> tape toast to a cat -> it spins forever and powers a town).
- Use a running visual gag through the middle (a counter going up like "BUTTER DOWN 11/11", a cartoon tester reacting: jaw drop, facepalm, eating the evidence).
- End on a pun or one-word punchline in big yellow text (e.g. "PURR-FECT", "TOAST-ALLY SOLVED").
- Keep jokes harmless and on-policy: no violence or injury; if an animal is in the gag, keep it cartoon-safe and add a tiny "(joke!)" tag.
