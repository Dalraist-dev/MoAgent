#!/usr/bin/python3

# Imports

import os
from dotenv import load_dotenv

from google import genai


# Global Variables

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

# Main Functions & Methods

def main():
    print("Hello from MoAgent!")

    response = client.models.generate_content(
        model='gemini-2.0-flash-001', 
        contents='Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.'
    )

    usage_data = response.usage_metadata
    prompt_token = usage_data.prompt_token_count
    response_token = usage_data.candidates_token_count

    print(response.text)
    print(f"Prompt Tokens: {prompt_token}")
    print(f"Response Tokens: {response_token}")


# Keep at End of File

if __name__ == "__main__":
    main()
