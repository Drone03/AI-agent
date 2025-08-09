import os
from google import genai
from google.genai import types
from config import MAX_CHARS

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Shows the content of a designated file under Max Characters.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to read.",
            ),
        },
        required=["file_path"],
    ),
)


def get_file_content(working_directory, file_path):
    abs_working_dir = os.path.abspath(working_directory)
    abs_targ_path = os.path.abspath(os.path.join(working_directory, file_path))
    if not abs_targ_path.startswith(abs_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    elif not os.path.isfile(abs_targ_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(abs_targ_path, "r") as f:
            content = f.read(MAX_CHARS)
            more = f.read(1)
            if more:
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return content
    except Exception as e:
        return f'Error: {str(e)}'

