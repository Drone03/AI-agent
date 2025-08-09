import os
import subprocess
from google import genai
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run the directed python file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to execute.",
            ),
            "args":  types.Schema(
                type=types.Type.STRING,
                description="A list of arguments to pass to the Python file. Optional.",
            ),
        },
        required=["file_path"],
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    abs_working_dir = os.path.abspath(working_directory)
    abs_targ_path = os.path.abspath(os.path.join(working_directory, file_path))
    try:
        if not abs_targ_path.startswith(abs_working_dir):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        elif not os.path.exists(abs_targ_path):
            return f'Error: File "{file_path}" not found.'
        elif not abs_targ_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'
        cmd = ["python", file_path] + args
        result = subprocess.run(
            cmd,
            cwd = working_directory,
            timeout = 30,
            capture_output = True,
            text = True
        )
        
        if not result.stdout and not result.stderr:
            return "No output produced."

        output_lines = []
        
        if result.stdout:
            output_lines.append("STDOUT:\n" + result.stdout)
        if result.stderr:
            output_lines.append("STDERR:\n" + result.stderr)
        if result.returncode !=0:
            output_lines.append(f"Process exited with code {result.returncode}")
        return "\n".join(output_lines)
    except Exception as e:
        return f"Error: executing Python file: {e}"
