from azure.storage.blob import BlobClient
import os
from pydub import AudioSegment
from openai import AzureOpenAI, azure_endpoint, api_key
from dotenv import load_dotenv

load_dotenv()

def download_audio_from_sas(
    sas_url: str,
    output_path: str = "audio.wav"
) -> str:
    """
    Downloads an audio file from Azure Blob Storage using a SAS URL
    and saves it locally.

    Args:
        sas_url (str): SAS URL of the blob
        output_path (str): Local file path to save the audio

    Returns:
        str: Path to the saved audio file
    """
    blob_client = BlobClient.from_blob_url(sas_url)
    audio_bytes = blob_client.download_blob().readall()

    with open(output_path, "wb") as f:
        f.write(audio_bytes)

    print(f"Audio file saved successfully at: {output_path}")
    return output_path
