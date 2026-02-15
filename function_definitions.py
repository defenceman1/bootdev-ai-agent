from google.genai import types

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
schema_get_files_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Retrieves the contens (up to 10000 characters) of a specified file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="A path of a file, relative to the working directory, that you want to read",
            ),
        },
    ),
)
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes text to a specified file relative to the working directory, if the underlying directorys does not exist, the function will create those",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="A path of a file, relative to the working directory, that you want to write to.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The text you want to write to the file",
            ),
        },
    ),
)

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runns a specified file as a python program relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="A path of a python file, relative to the working directory, that you want to execute.",
            ),
            "arguments": types.Schema(
                type=types.Type.STRING,
                description="More arguments you want to pass to the execution of the python file, like -v for verbose",
            ),
        },
    ),
)

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_files_content,
        schema_write_file,
        schema_run_python_file,
    ],
)
