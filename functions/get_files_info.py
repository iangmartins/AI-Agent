import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    work_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(work_dir_abs, directory))
    valid_target_dir = os.path.commonpath([work_dir_abs, target_dir]) == work_dir_abs
    
    if valid_target_dir == False:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    
    target_dir_contents = ""
    
    try:
        for content in os.listdir(target_dir):
            target_dir_contents += f"\n- {content}: file_size={os.path.getsize(os.path.join(target_dir, content))} bytes, is_dir={os.path.isdir(os.path.join(target_dir, content))}"
            
        return target_dir_contents
    except Exception as e:
        return f"Error: {e}"
    
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)