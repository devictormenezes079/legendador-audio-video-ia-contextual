import os
from openai import OpenAI
from moviepy import AudioFileClip 
from dotenv import load_dotenv

load_dotenv()

def legendar(caminho_arquivo, contexto=""): # O "" evita erros se o contexto vier vazio
    client = OpenAI() 

    nome_base, extensao_com_ponto = os.path.splitext(caminho_arquivo)
    arquivo_temporario = "temp_audio_teste.mp3"

    try:
        audio = AudioFileClip(caminho_arquivo)
        audio.write_audiofile(arquivo_temporario, bitrate='128k', logger=None)
        audio.close() 

        with open(arquivo_temporario, "rb") as arquivo_audio:
            transcricao = client.audio.transcriptions.create(
                file=arquivo_audio,
                model="whisper-1",
                language="pt",
                response_format="srt",
                prompt=contexto
            )
        return transcricao

    except Exception as e:
        print(f"Erro no processamento: {e}")
        return None
    finally:
        if os.path.exists(arquivo_temporario):
            os.remove(arquivo_temporario)