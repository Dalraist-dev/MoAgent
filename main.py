#!/usr/bin/python3

# Imports

import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from config import *
from call_function import call_function


# Main Functions & Methods

def main():

    # API Keys

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    
    # Available Functions

    available_functions = types.Tool(
    function_declarations = [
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

When the user asks about code project - they are referring to the working directory.
So, you should typically start by looking at the project's files,
and figuring out how to run the project and how to run it's tests,
you'll always want to test the tests and the actual project to verify that behavior is working.
All paths you provide should be relative to the working directory.
You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""
    
    # Primary 

    # The sys.argv variable is a list of strings representing all the command
    # line arguments passed to the script. The first element is the name of the
    # script, and the rest are the arguments. Be sure to import sys to use it.
    if len(sys.argv) < 2:
        print(
            "Please run program with a query. For example: Why is MoAgent the best? Alternatively, you can add --verbose after the prompt for additional usage details."
            )
        sys.exit(1)

    verbose_flag = False

    if len(sys.argv) == 3 and sys.argv[2] == "--verbose":
        verbose_flag = True

    user_prompt = sys.argv[1]
           
    messages = [
        types.Content(role = "user", parts = [types.Part(text = user_prompt)]),
    ]

    config_types = types.GenerateContentConfig(
        tools=[available_functions], system_instruction=system_prompt
        )

    # AI Function Loop

    max_iteration = 20

    for i in range(0, max_iteration):

        response = client.models.generate_content(
            model = 'gemini-2.0-flash-001', 
            contents = messages,
            config = config_types
        )

        if response is None or response.usage_metadata is None:
            print("Irregular or No Response received.")
            return
        
        # Additional Parameters for Verbose
        usage_data = response.usage_metadata
        prompt_token = usage_data.prompt_token_count
        response_token = usage_data.candidates_token_count

        if verbose_flag:
            print(f"User prompt: {user_prompt}")
            print(f"Prompt tokens: {prompt_token}")
            print(f"Response tokens: {response_token}")
        
        if response.candidates:
            for candidate in response.candidates:
                if candidate is None or candidate.content is None:
                    continue
                # Appends the Content from the candidate. It contains the equivalent
                # of the response. Such as "I want to call get_files_info..." Which
                # brings it into the conversation loop/messages list.
                messages.append(candidate.content)

        if response.function_calls:
            for function_call_part in response.function_calls:
                result = call_function(function_call_part, verbose_flag)
                # Appends the Content for the Tool response from call_function.py 
                # to the messages list
                messages.append(result)
        else:
            # Final Agent text message
            print(response.text)
            return

# Keep at End of File

if __name__ == "__main__":
    main()
