import os
from unittest import result
from openai import AzureOpenAI, azure_endpoint, api_key
from dotenv import load_dotenv
load_dotenv()

def translate_transcript_to_english(
    input_txt_path: str,
    output_translated_txt_path: str = "translated_text.txt",
    model: str = "gpt-5-nano",
) -> str:
    """
    Translates a transcript file to English using Azure OpenAI
    and saves the translated text to a file.

    Args:
        input_txt_path (str): Path to input transcript (.txt)
        output_txt_path (str): Output translated file path
        model (str): Azure OpenAI model name

    Returns:
        str: Translated English text
    """
    client = AzureOpenAI(
        api_version="2024-12-01-preview",
        azure_endpoint=os.getenv("azure_endpoint"),
        api_key=os.getenv("api_key"),
    )

    with open(input_txt_path, "r", encoding="utf-8") as f:
        source_text = f.read()

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": (
                    "Translate the given text into English while preserving the original context and meaning. Seperate the agent and customer utterance sequesntilly.This survey is regarding New Hollande brand tractor and agent would ask feedback questions and ask for ratings. "
                ),
            },
            {
                "role": "user",
                "content": source_text,
            },
        ],
        max_completion_tokens=16384,
    )

    translated_text = response.choices[0].message.content

    with open(output_translated_txt_path, "w", encoding="utf-8") as f:
        f.write(translated_text)
    print("Translated Text:\n", translated_text)
    print(f"Translated text saved to: {output_translated_txt_path}")
    return  translated_text

if __name__ == "__main__":
    translate_transcript_to_english(r"C:\Users\shrikant.bhosale\Desktop\azure\translated_text.txt")