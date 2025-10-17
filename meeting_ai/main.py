import sys
import os
import time
from mutagen import File as AudioFile
from diarize import diarize_and_transcribe
from summarize import assemble_summary
from pdf_export import export_to_pdf

def extract_date(path: str) -> str:
    try:
        audio = AudioFile(path)
        ts = audio.tags.get("date") or os.path.getmtime(path)
    except:
        ts = os.path.getmtime(path)
    return time.strftime("%Y-%m-%d", time.localtime(float(ts)))

def main(input_path: str, is_audio: bool):
    date = extract_date(input_path)
    if is_audio:
        segments = diarize_and_transcribe(input_path)
    else:
        with open(input_path, "r", encoding="utf-8") as f:
            text = f.read()
        segments = [{"speaker": "Texto", "text": text}]
    ata = assemble_summary(segments)
    export_to_pdf(ata, date)
    print("Ata gerada com sucesso!")

if __name__ == "__main__":
    path = sys.argv[1]
    flag = sys.argv[2].lower() == "true"
    main(path, flag)
