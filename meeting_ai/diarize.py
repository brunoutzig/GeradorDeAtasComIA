from pyannote.audio import Pipeline
from transcribe import transcribe
import os

def diarize_and_transcribe(audio_path: str) -> list[dict]:
    pipeline = Pipeline.from_pretrained("pyannote/speaker-diarization")
    diarization = pipeline(audio_path)
    segments = []
    for turn, _, speaker in diarization.itertracks(yield_label=True):
        temp = f"chunk_{turn.start:.1f}_{turn.end:.1f}.wav"
        os.system(f"ffmpeg -y -i {audio_path} -ss {turn.start} -to {turn.end} -ar 16000 -ac 1 {temp}")
        text = transcribe(temp)
        os.remove(temp)
        segments.append({'speaker': speaker, 'text': text})
    return segments
