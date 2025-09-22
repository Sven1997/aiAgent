import os
from config import MAX_CHARACTER
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Lists the file content up to the first {MAX_CHARACTER} characters.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to list the content of. If not provided, returns error message.",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    abs_working_dir = os.path.abspath(working_directory)
    target_file = os.path.abspath(os.path.join(working_directory, file_path))
    if not target_file.startswith(abs_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(target_file, "r") as f:
            file_content_string = f.read(MAX_CHARACTER)
            if os.path.getsize(target_file) > MAX_CHARACTER:
                file_content_string += (
                    f'[...File "{file_path}" truncated at {MAX_CHARACTER} characters]'
                )
        return file_content_string
    except Exception as e:
        return f'Error reading file "{file_path}": {e}'