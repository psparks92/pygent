import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        path = os.path.join(working_directory, directory)
        print(f"path:{path}, wordir:{working_directory}, abs:{os.path.abspath(path)}")
        if not os.path.abspath(path).startswith(os.path.abspath(working_directory)):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(path):
            return f'Error: "{path}" is not a directory'
        contents = list(map(lambda f: {"is_dir": os.path.isdir(os.path.join(path,f)), "path_name": f, "file_size": os.path.getsize(os.path.join(path, f))}, os.listdir(path)))
        return "\n".join(list(map(print_contents,contents)))
    except ex:
        return f"Error: {ex}"

def print_contents(content):
    return f"- {content['path_name']} file_size={content['file_size']} bytes, is_dir={content['is_dir']}"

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
