from azure.core.credentials import AzureKeyCredential
from azure.ai.transcription import TranscriptionClient
from azure.ai.transcription.models import TranscriptionContent, TranscriptionOptions, TranscriptionDiarizationOptions
import os

from dotenv import load_dotenv
load_dotenv()

def transcribe_audio_file(
    audio_file_path: str,
    locale: str = "hin-IN",
    output_txt_path: str = "transcript.txt",
) -> str:
    """
    Transcribes a local audio file using Azure AI Transcription
    and saves the transcript to a text file.

    Args:
        audio_file_path (str): Path to local audio file
        locale (str): Language locale (e.g., 'hin-IN', 'en-IN')
        output_txt (str): Output transcript file name

    Returns:
        str: Final combined transcription text
    """
    endpoint = os.environ["ENDPOINT"]
    api_key = os.environ["SPEECH_KEY"]

    client = TranscriptionClient(
        endpoint=endpoint,
        credential=AzureKeyCredential(api_key),
    )
    diarization_options = TranscriptionDiarizationOptions(
            max_speakers=2  # Hint for maximum number of speakers (2-35)
        )
    with open(audio_file_path, "rb") as audio_file:
        options = TranscriptionOptions(locales=[locale], diarization_options=diarization_options)
        request_content = TranscriptionContent(
            definition=options,
            audio=audio_file,
        )

        result = client.transcribe(request_content)
    #print("Transcription Result ****************:", result)
    transcript_text = result.combined_phrases[0].text
    print(f"\nTranscription:\n{transcript_text}")

    if result.phrases:
        print("\nDetailed phrases:")
        for phrase in result.phrases:
            start = phrase.offset_milliseconds
            end = start + phrase.duration_milliseconds
            print(f"  [{start}ms - {end}ms]: {phrase.text}")

    with open(output_txt_path, "w", encoding="utf-8") as f:
        f.write(transcript_text)

    print(f"\nTranscript saved to: {output_txt_path}")
    return output_txt_path
    

    