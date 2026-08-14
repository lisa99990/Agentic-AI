"""
Day 1 Project: COmpare Gemini outputs accross different temperature settings

This script sends the same prompt to Gemini API three times, each at different temperature, 
and prints result side by side so you can see how temperature affects randomness/creativity in the output.

Setup:
1. pip install google-genai
2. Set your GOOGLE_API_KEY environment variable to your API key.
"""

from dotenv import load_dotenv
from google import genai
from google.genai import types
import os

load_dotenv()  # Load environment variables from .env file
MODEL = "gemini-2.5-flash"

PROMPT ="Write a two sentence description of a rainy day in a city"

TEMPERATURES = [0.0, 0.7, 1.2]

# how many times to repeat each temperature so you can see whether low temperature stays consistent while high tempertaure varies
RUNS_PER_TEMPERATURE = 3

def call_gemini(client: genai.Client, prompt: str, temperature: float) -> str:
    """Call Gemini once with a given temperature and return text response."""
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=temperature,),
    )
    return response.text.strip()

def main():
    client = genai.Client()

    print(f"Prompt: {PROMPT!r}\n")
    print("="* 70)

    for temp in TEMPERATURES:
        print(f"\nTemperature: {temp}\n")
        print("-"* 70)
        for run in range(1, RUNS_PER_TEMPERATURE +1):
            try:
              output = call_gemini(client, PROMPT, temp)
            except Exception as e:
                output = f"[Error calling API: {e}]"
            print(f"Run {run}: {output}\n")

    print("\n" + "=" * 70)
    print(
        "Notice: at temperature 0.0 the outputs should be identical or nearly\n"
        "identical across all 3 runs. As temperature increases toward 1.2, the\n"
        "wording, structure, and even the ideas used should start to vary more\n"
        "between runs."
    )

if __name__ == "__main__":
    main()






