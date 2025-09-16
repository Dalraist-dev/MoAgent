import os
from config import MAX_CHARS

# Functions
def write_file(working_directory, file_path, content):

    # Create absolute path of working directory & file path
    abs_wd_path = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    # if file is not in working directory
    # Return error string that AI can read.
    if not abs_file_path.startswith(abs_wd_path):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    # MAIN - Get File Content but reduce if over 10k Characters

    # Grab and store parent direcory of the absolute file path
    parent_directory = os.path.dirname(abs_file_path)
    
    # If the directory does not already exist
    if not os.path.isdir(parent_directory):
        # Create a Try/Except as there is a chance for failure while create new directory
        try:
            os.makedirs(parent_directory)
        except Exception as e:
            return f"Could not create parent directory: {parent_directory} = {e}"
        
    # Try/Except to catch when it fails
    try:
    # Open this file and while inside, we will refer to it as f
    # The "with" ensures that the file is closed automatically when done
    # The "w" is what advises it to open to "write" versus read or execute
        with open(abs_file_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Failed to write to file: {file_path}, {e}"