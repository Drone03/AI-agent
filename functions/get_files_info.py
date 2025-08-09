import os
from google import genai
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)


def get_files_info(working_directory, directory="."):
    abs_path = os.path.abspath(working_directory)
    targ_path = os.path.join(working_directory, directory)
    abs_targ_path = os.path.abspath(targ_path)
    if not abs_targ_path.startswith(abs_path):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    elif not os.path.isdir(abs_targ_path):
        return f'Error: "{directory}" is not a directory'
    else:
        items = os.listdir(abs_targ_path)
        result_lines = []
        for item in items:
            item_path = os.path.join(abs_targ_path, item)
            line = f'- {item}: file_size={os.path.getsize(item_path)} bytes, is_dir={os.path.isdir(item_path)}'
            result_lines.append(line)
        return '\n'.join(result_lines)
