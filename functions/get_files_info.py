import os

# Functions
def get_files_info(working_directory, directory="."):

    # Create absolute path of working directory and directory
    abs_wd_path = os.path.abspath(working_directory)
    abs_dir_path = os.path.abspath(os.path.join(working_directory, directory))

    # if directory is not a direcotry or not in working directory
    # Return error string that AI can read.
    if not os.path.isdir(abs_dir_path):
        return f'Error: "{directory}" is not a directory'
    if not abs_dir_path.startswith(abs_wd_path):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    # Example Format Needed for Content Message
    # - README.md: file_size=1032 bytes, is_dir=False
    # - src: file_size=128 bytes, is_dir=True
    # - package.json: file_size=1234 bytes, is_dir=False

    # Creates Content Message from contents of the Absolute Directory Path
    content_message = ""
    contents = os.listdir(abs_dir_path)
    for content in contents:
        content_path = os.path.join(abs_dir_path, content)
        is_dir =  os.path.isdir(content_path)
        file_size = os.path.getsize(content_path)
        content_message += f"- {content}: file_size={file_size} bytes, is_dir={is_dir}\n"
    return content_message

