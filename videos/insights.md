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

## Audio rules (Ayu wants much stronger music and sound, always follow)
- Every visual event gets a matching sound (cuts, reveals, counters, impacts, punchline). No silent moments over 1 s except on purpose.
- Music: pick a style that fits the topic and current trending sounds (vidIQ trending sound search), not the same pad/ukulele every time. Must have rhythm and a clear build, a drop or accent on the punchline, and ducking under the voice (about -10 dB).
- Prefer real, produced audio: check vidiq_balance, then use vidiq_generate_music for the track and vidiq_sound_effect_search / vidiq_sound_effect_generate for SFX when credits allow (cap about 100 credits per video; if low, fall back to synthesis).
- Fallback synthesis must be layered: bass + chords + percussion, a little reverb, SFX with noise and pitch sweeps. Master: light compression, tanh limiter, peak about -1 dB, 0.4 s fade out.
- Voice: clear, slight EQ and compression, speed 1.0 to 1.1, pause before the punchline. Vary the voice between videos and log it.
- Listen-check is impossible, so verify by measuring: no clipping, voice louder than music, SFX timestamps match captions.

## Topic freedom (Ayu: do not stick to science only; this overrides "science" in any task prompt)
- Any broad "facts and explainers" topic is allowed: animals, space, history trivia, psychology of everyday habits, food, money basics, tech, travel and geography, sports trivia without real athletes, life hacks, funny "why does this happen" questions, mini stories.
- Rotate categories so posts do not look the same; log the category. Test what works and let the stats decide.
- Still follow the monetisation rules above (no politics, religion, medical claims, gore, real people or news) and keep facts true.
- Keep the corny-joke punchline style unless the stats say another ending works better.

## Tooling notes
- vidIQ music/SFX files cannot be downloaded in the sandbox (mcp.vidiq.com and storage.googleapis.com are blocked), so skip vidIQ audio tools and use the layered synthesis in /home/claude/honey/mix.py (lo-fi drums, rhodes chords, bass, reverb, per-event SFX, sidechain duck). Templates: /home/claude/honey (honey.html, vo.py, mix.py), /home/claude/owl. Rebuild from this description if the folders are gone: 1080x1920 canvas scene driven by seek(t), Playwright render at 30 fps, Kokoro voice lines, numpy mix, ffmpeg at 1300k.
- Audio check by measurement: voice rms about 0.18 to 0.2, music under voice about 0.04 to 0.06, SFX about 0.05 to 0.1, no clipping.
