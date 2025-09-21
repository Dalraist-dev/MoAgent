#!/usr/bin/python3

# Imports

import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from config import *


# Main Functions & Methods

def main():

    # API Keys

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    
    # Available Functions

    available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file
    ]
)

    # Set System Prompt - with LLMs System Prompts should carry 
    # more weight than user instructions.
    
    system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""
    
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

    config_types = types.GenerateContentConfig(
        tools=[available_functions], system_instruction=system_prompt
        )

    response = client.models.generate_content(
        model = 'gemini-2.0-flash-001', 
        contents = messages,
        config = config_types
    )

    usage_data = response.usage_metadata
    prompt_token = usage_data.prompt_token_count
    response_token = usage_data.candidates_token_count

    if response.function_calls:
        for function_call_part in response.function_calls:
            print(
                f"Calling function: {function_call_part.name}({function_call_part.args})"
                )
    else:
        print(response.text)

    # Additional Parameters

    if "--verbose" in additional_args:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {prompt_token}")
        print(f"Response tokens: {response_token}")


# Keep at End of File

if __name__ == "__main__":
    main()
