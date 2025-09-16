import os
from config import MAX_CHARS

# Functions
def get_file_content(working_directory, file_path):

    # Create absolute path of working directory & file path
    abs_wd_path = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    # if file is not a file or not in working directory
    # Return error string that AI can read.
    if not os.path.isfile(abs_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    if not abs_file_path.startswith(abs_wd_path):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    # MAIN - Get File Content but reduce if over 10k Characters

    content_string = "" # Initial empty string

    # Try and return expceptions as required
    try:
    # Open this file and while inside, we will refer to it as f
    # The "with" ensures that the file is closed automatically when done
    # The "r" is what advises it to open to "read" versus write or execute
    # f.read(MAX_CHARS) is what limits the characters included in the new string
        with open(abs_file_path, "r") as f:
            content_string = f.read(MAX_CHARS)
            if len(content_string) >= MAX_CHARS:
                # adding the additional data to AI if it was truncated
                content_string += (
                    f'[...File "{abs_file_path}" truncated at 10000 characters]'
                )
        return content_string
    
    except Exception as e:
        return f"Exception reading file: {e}"
