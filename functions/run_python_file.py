import os
import subprocess

# Functions

# The : str is called Type Hinting. Totally Optional in Python but can help
# some tools you use in your editor.
def run_python_file(working_directory: str, file_path: str, args = []): 
    
    # Create absolute path of working directory & file path
    abs_wd_path = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    # if file is not in working directory or not a file or not a python file
    # Return error string that AI can read.
    if not abs_file_path.startswith(abs_wd_path):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(abs_file_path):
        return f'Error: File "{file_path}" not found.'
    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        # Adds standard args to the user's args for use with subprocess.run
        final_args = ["python3", file_path]
        final_args.extend(args)
        output = subprocess.run(
            final_args, cwd = abs_wd_path, timeout=30, capture_output = True
        )
        # Return the following which are Linux streams, The Standard Outpout and/or
        # the Standard Error Code. Gives feedback to AI on what went wrong or right
        # while running the python file.
        final_string = f"""
STDOUT: {output.stdout}
STDERR: {output.stderr}
"""
        # No output at all
        if output.stdout == "" and output.stderr == "":
            final_string += f"No output produced."
        # If return code is not 0, then there was an error
        # and we want to include the code for AI
        if output.returncode != 0:
            final_string += f"Process exited with code {output.returncode}"

        return final_string
    
    except Exception as e:
        return f"Error: executing Python file: {e}"