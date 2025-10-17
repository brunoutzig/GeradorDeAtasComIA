import os
import openai
from dotenv import load_dotenv

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

def chunk_text(text: str, max_chars: int = 15000) -> list[str]:
    return [text[i:i+max_chars] for i in range(0, len(text), max_chars)]

def summarize_chunk(chunk: str) -> str:
    prompt = (
        "Resuma este trecho de reunião, extraindo Pontos Principais, Decisões e Próximas Ações:\n\n" + chunk
    )
    resp = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{'role':'user','content':prompt}],
        temperature=0.2,
        max_tokens=500
    )
    return resp.choices[0].message.content.strip()

def assemble_summary(raw_segments: list[dict]) -> str:
    raw_text = "\n".join(f"{seg['speaker']}: {seg['text']}" for seg in raw_segments)
    parts = [summarize_chunk(c) for c in chunk_text(raw_text)]
    combined = "\n\n".join(parts)
    prompt = (
        "A partir dos resumos abaixo, gere a ata completa com:\n"
        "Título;\nData;\nParticipantes;\nPontos Principais;\nDecisões;\nPróximas Ações.\n\n" + combined
    )
    resp = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{'role':'user','content':prompt}],
        temperature=0.2,
        max_tokens=800
    )
    return resp.choices[0].message.content.strip()
