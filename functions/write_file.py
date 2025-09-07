import os
from google.genai import types

def write_file(working_directory, file_path, content):
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    abs_workdir = os.path.abspath(working_directory)
    if not abs_file_path.startswith(abs_workdir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    dir_path = os.path.join("/".join(abs_file_path.split("/")[:-1]))
    if not os.path.exists(dir_path):
        os.makedirs(dir_path)
    with open(abs_file_path, "w") as f:
        f.write(content)
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes provided contents to the specified file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file to write to. If the file or any part of the path doesn't exist, it will be created.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The file contents to be written.",
            ),
        },
    ),
)
