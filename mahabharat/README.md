# महाभारत — Hindi Reel Series

Daily Instagram Reels retelling the Mahabharata from the Gita Press edition (Vol 1: Adi + Sabha Parva), in Toon Puppet style, rendered entirely in code (no paid AI video).

## Folders
- `scripts/` — Hindi narration per episode (written from the book; page refs in each episode file)
- `audio/` — narration WAVs (Google AI Studio TTS, voice "Arlo")
- `videos/` — finished 1080x1920 MP4 reels
- `code/` — renderer
  - `puppet.py` — shared character rig (male and female)
  - `characters/` — one file per character; each fixes that character's face, colours and costume, so they look the same in every episode
  - `locations/` — one file per place
  - `engine.py` — caption chunking, Whisper alignment to the voice, lip-sync, tanpura music, ASS captions, ffmpeg render
  - `episodes/epNN.py` — scene list for each episode

## Render an episode
```
pip install cairocffi faster-whisper numpy
apt install fonts-noto-core ffmpeg
cd code && python3 episodes/ep03.py ../audio/ep03.wav ../videos/ep03.mp4
```

## Episodes
| # | Title | Book |
|---|---|---|
| 1 | कथा का आरंभ | Adi 1, p.27-30 |
| 2 | महाभारत का लेखन | Adi 1, p.36-39 |
| 3 | सरमा का शाप | Paushya, p.135-137 |
| 4 | उत्तंक की गुरुदक्षिणा | Paushya, p.148-151 |
| 5 | तक्षक और नागलोक | Paushya, p.151-155 |
