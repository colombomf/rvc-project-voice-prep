# RVC Audio Slicer

A small utility for slicing long character voice recordings into clean individual clips for RVC voice model training [RVC](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI).

Built while making a Cyberpunk 2077 mod. Works for any game or project where you have a long audio file of a character's voice lines and need to split it into training data.

---

## What it does

Takes a single long audio file (MP4, WAV, MP3) and splits it into individual clips by detecting silence between lines. Exports clean WAV files ready to drop into RVC.

---

## Requirements

- Python 3.10+
- ffmpeg installed and on your PATH — download from [gyan.dev](https://www.gyan.dev/ffmpeg/builds/)
- pydub

```
pip install pydub
```

---

## Usage

Place `slice.py` in the same folder as your audio file, rename your file to `input.mp4`, then run:

```
python slice.py
```

Clips will be exported to `sliced_output/` as numbered WAV files:
```
sliced_output/
  clip_0000.wav
  clip_0001.wav
  clip_0002.wav
  ...
```

---

## Settings

The defaults are tuned for Cyberpunk 2077 dialogue audio. If you're getting too few or too many clips, edit these values in `slice.py`:

| Setting | Default | What it does |
|---|---|---|
| `min_silence_len` | 200 | Minimum silence length in ms to treat as a split point |
| `silence_thresh` | -50 | Volume level in dBFS considered silence — lower = more sensitive |
| `keep_silence` | 150 | Ms of silence to keep at the start/end of each clip |
| `min clip length` | 2000 | Clips shorter than this (ms) are discarded |
| `max clip length` | 15000 | Clips longer than this (ms) are discarded |

**If you get too few clips:** lower `silence_thresh` (try -45, -40)
**If you get too many tiny clips:** raise `min_silence_len` (try 300, 400)

---

## Notes

- Works with MP4, WAV, MP3 and most common audio formats
- For CP2077 specifically: 150-200 clips from a clean live voice recording is enough for a solid RVC model. 
- Separate live voice and holo/phone voice before slicing. They have different acoustic qualities and should be trained separately or kept as distinct datasets