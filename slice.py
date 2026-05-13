from pydub import AudioSegment
from pydub.silence import split_on_silence
import os

audio = AudioSegment.from_file("input.mp4")
chunks = split_on_silence(
    audio,
    min_silence_len=200,
    silence_thresh=-50,
    keep_silence=150
)

os.makedirs("sliced_output", exist_ok=True)

count = 0
for chunk in chunks:
    if 2000 <= len(chunk) <= 15000:
        chunk.export(f"sliced_output/clip_{count:04d}.wav", format="wav")
        count += 1

print(f"Done. {count} clips exported.")