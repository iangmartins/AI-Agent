import os
from google.genai import types

def write_file(working_directory, file_path, content):
    work_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(work_dir_abs, file_path))
    valid_target_dir = os.path.commonpath([work_dir_abs, target_file]) == work_dir_abs
    
    if not valid_target_dir:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    if os.path.isdir(target_file):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    
    try:
        os.makedirs(os.path.dirname(target_file), exist_ok=True)
        
        with open(target_file, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes to file in a specified directory relative to the working directory, overwriting its contents and showing how many characters wore written",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to file that you will write to, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="What will be written to the file"
            )
        },
        required=["file_path", "content"]
    ),
)