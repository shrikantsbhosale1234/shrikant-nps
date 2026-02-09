from time import time
import asyncio
import aiofiles
#from turtle import delay
from azure.storage.blob import BlobClient
import os
from pydub import AudioSegment
from openai import AzureOpenAI, azure_endpoint, api_key
from dotenv import load_dotenv
load_dotenv()
from azure.core.credentials import AzureKeyCredential
from azure.ai.transcription import TranscriptionClient
from azure.ai.transcription.models import TranscriptionContent, TranscriptionOptions
from unittest import result

from read_audio_from_blob_1 import download_audio_from_sas
from audio_transcription_2 import transcribe_audio_file
from translate_text_to_eng_3 import translate_transcript_to_english
from analysis import script_adherence_and_compliance 


def remove_existing_files(*file_paths):
    for file_path in file_paths:
        if os.path.exists(file_path):
            os.remove(file_path)
try:
    remove_existing_files("audio.wav", "transcript.txt", "translated_text.txt", "final_analysis.json")
except Exception as e:
    print(f"Error removing files: {e}")

#latest start
from fastapi import FastAPI
import uvicorn
from read_audio_from_blob_1 import download_audio_from_sas
from audio_transcription_2 import transcribe_audio_file
from translate_text_to_eng_3 import translate_transcript_to_english
#from transcript_analysis import client, detect_sentiment_emotion, call_summary_and_desposition, follow_up_task_reminders, script_adherence_and_compliance, customer_confirmation
app = FastAPI()
@app.post("/analyze_conversation/")
async def analyze_conversation(sas_url_of_audio_data: str):
    """
    Analyze the given conversation JSON string using various Azure OpenAI functions.
    """
    translate_transcript_to_english(transcribe_audio_file(download_audio_from_sas(sas_url = sas_url_of_audio_data))),
    await asyncio.sleep(5)
    return {
        #"audio_file_path": download_audio_from_sas(sas_url = sas_url_of_audio_data),
        #"transcript_file": transcribe_audio_file(download_audio_from_sas(sas_url = sas_url_of_audio_data)),
        #"translated_transcript_file": translate_transcript_to_english(transcribe_audio_file(download_audio_from_sas(sas_url = sas_url_of_audio_data))),
        "script_adherence_and_compliance": script_adherence_and_compliance(translate_transcript_to_english(transcribe_audio_file(download_audio_from_sas(sas_url = sas_url_of_audio_data))))
        }

if __name__ == "__main__":

    uvicorn.run(app, host="0.0.0.0", port=8000)

