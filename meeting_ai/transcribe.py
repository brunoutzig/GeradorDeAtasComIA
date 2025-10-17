from pydub import AudioSegment
import whisper
import os

def transcribe(audio_path: str, model_name: str = "base") -> str:
    audio = AudioSegment.from_file(audio_path)
    audio = audio.set_frame_rate(16000).set_channels(1)
    tmp = "temp.wav"
    audio.export(tmp, format="wav")
    model = whisper.load_model(model_name)
    result = model.transcribe(tmp)
    os.remove(tmp)
    return result["text"]
