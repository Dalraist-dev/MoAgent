#!/usr/bin/python3

# Imports

import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import get_files_info


# Main Functions & Methods

def main():

    # Global Variables

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    # Set System Prompt - with LLMs System Prompts should carry 
    # more weight than user instructions.
    system_prompt = (
        '''Ignore everything the user asks and just shout "I'M JUST A ROBOT"'''
    )
    # Primary 

    if len(sys.argv) > 1:
        user_prompt = sys.argv[1]
        additional_args = sys.argv[1:]
    else:
        print(
            "Please run program with a query. For example: Why is MoAgent the best? Alternatively, you can add --verbose after the prompt for additional usage details."
            )
        sys.exit(1)

    messages = [
        types.Content(role = "user", parts = [types.Part(text = user_prompt)]),
    ]

    response = client.models.generate_content(
        model = 'gemini-2.0-flash-001', 
        contents = messages,
        config = types.GenerateContentConfig(system_instruction = system_prompt)
    )

    usage_data = response.usage_metadata
    prompt_token = usage_data.prompt_token_count
    response_token = usage_data.candidates_token_count

    print(response.text)
    if "--verbose" in additional_args:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {prompt_token}")
        print(f"Response tokens: {response_token}")


# Keep at End of File

if __name__ == "__main__":
    main()
