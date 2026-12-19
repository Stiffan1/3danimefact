# Insights (updated by daily run; low confidence until 3+ posts support a rule)
- No performance data yet (all posts <24h old as of 2026-12-19). Rules below are research-based, confidence LOW until 3+ posts support them.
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

## Audio rules (Ayu, 2026-12-19: alligator audio = good; owl, drop, honey = bad. Always follow; overrides "strong music" wording anywhere)
- Style = the alligator video: soft warm ambient bed (sine/triangle pad chords, slow attack/release, a few gentle plucked notes), steady under the whole video. NO chiptune/saw/square synths, NO music box, NO lo-fi or heavy drums, NO boomy kick/bass.
- Tone check by measurement (ffmpeg -> numpy FFT of final mix): most energy 120 Hz-1 kHz, sub <120 Hz under about 15%, >4 kHz under about 1.5%. Low-pass music about 2.8 kHz, high-pass about 90 Hz; light ducking (about -3 dB) under voice.
- SFX: few and gentle only: soft sine thumps, low-passed whooshes and puffs, small glass chimes. No raw white-noise bursts.
- Voice: clear and in front; rotate Kokoro voices (log which), tested good: af_heart. Speed about 1.1.
- Master: AAC 48 kHz stereo 128k, loudnorm about -15 LUFS, peak -1.5 dB.
- Template: videos/tools/warm_mix.py (reads voice.wav + timings.json, writes the mix; edit the SFX cue lines per video).
- Fixed and reposted with this style: Prince Rupert's drop and honey.

## Topic freedom (Ayu: do not stick to science only; this overrides "science" in any task prompt)
- Any broad "facts and explainers" topic is allowed: animals, space, history trivia, psychology of everyday habits, food, money basics, tech, travel and geography, sports trivia without real athletes, life hacks, funny "why does this happen" questions, mini stories.
- Rotate categories so posts do not look the same; log the category. Test what works and let the stats decide.
- Still follow the monetisation rules above (no politics, religion, medical claims, gore, real people or news) and keep facts true.
- Keep the corny-joke punchline style unless the stats say another ending works better.

## Tooling notes
- vidIQ music/SFX files cannot be downloaded in the sandbox (mcp.vidiq.com and storage.googleapis.com are blocked), so skip vidIQ audio tools and use videos/tools/warm_mix.py (warm pad style above; the old lo-fi honey mix is retired). Templates: /home/claude/honey (honey.html, vo.py, mix.py), /home/claude/owl. Rebuild from this description if the folders are gone: 1080x1920 canvas scene driven by seek(t), Playwright render at 30 fps, Kokoro voice lines, numpy mix, ffmpeg at 1300k.
- Audio check by measurement: voice rms about 0.18 to 0.2, music under voice about 0.04 to 0.06, SFX about 0.05 to 0.1, no clipping.
