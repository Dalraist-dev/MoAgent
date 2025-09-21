# Imports

from google.genai import types

# Variables

MAX_CHARS = 10000

# Function Schema

schema_get_files_info = types.FunctionDeclaration(
    name = "get_files_info",
    description = "Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters = types.Schema(
        type=types.Type.OBJECT,
        properties = {
            "directory": types.Schema(
                type=types.Type.STRING,
                description = "The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

schema_get_file_content = types.FunctionDeclaration(
    name = "get_file_content",
    description="Gets the contents of the given file as a string, constrained to the working directory.",
    parameters = types.Schema(
        type = types.Type.OBJECT,
        properties = {
            "file_path": types.Schema(
                type = types.Type.STRING,
                description = "The path to the file, from the working directory.",
            ),
        },
    ),
)

schema_run_python_file = types.FunctionDeclaration(
    name = "run_python_file",
    description="Runs a python file with the python3 interpreter. Accepts additional CLI args as an optional array.",
    parameters = types.Schema(
        type=types.Type.OBJECT,
        properties = {
            "file_path": types.Schema(
                type=types.Type.STRING,
                description = "The file to run, relative to the working directory.",
            ),
            "args": types.Schema(
                type = types.Type.ARRAY,
                description = "An optional array of strings to be used as the CLI args for the Python file.",
                items = types.Schema(
                    type = types.Type.STRING,
                )
            ),
        },
    ),
)

schema_write_file = types.FunctionDeclaration(
    name = "write_file",
    description = "Overwrites an existing file or writes to a new file if it doesn't exist (an creates required parent dirs safely), constained to the current working directory.",
    parameters = types.Schema(
        type=types.Type.OBJECT,
        properties = {
            "file_path": types.Schema(
                type = types.Type.STRING,
                description = "The path to the file to write, from the working directory.",
            ),
            "content": types.Schema(
                type = types.Type.STRING,
                description = "The contents to write to the file as a string.",
            ),
        },
    ),
)