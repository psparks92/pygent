import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    print(f"{file_path}")
    print("args")
    print(args)
    print("endargs")
    try:
        abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
        abs_workdir = os.path.abspath(working_directory)
        if not abs_file_path.startswith(abs_workdir):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.exists(abs_file_path):
            return f'Error: File "{file_path}" not found.'
        if not file_path.lower().endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'
        args = ["python3",abs_file_path] + args
        result = subprocess.run(args, timeout=30, capture_output=True)
        output = f"STDOUT:{result.stdout}\nSTDERR:{result.stderr}"
        if result.returncode != 0:
            output = output + f"\nProcess exited with code {result.returncode}"
        if not result.stdout:
            output = output + "\nNo output produced."
        return output
    except ex:
        print(ex)

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes the specified python file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The python file to execute",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items = types.Schema(
                    type = types.Type.STRING,
                    description="The argument passed to the command"
                ),
                description="The args to be passed to the file. Defaults to an empty array",
            ),
        },
    ),
)
