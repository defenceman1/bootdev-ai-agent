import os
import subprocess


def run_python_file(working_directory, file_path, args=None):
    working_dir_abs = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_path = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs
    command = ["python", target_path]
    if args:
        command.extend(args)

    if not valid_path:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    elif not os.path.isfile(target_path):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    elif not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'
    else:
        try:
            child = subprocess.run(
                command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30
            )
            res = ""

            if child.returncode != 0:
                res += f"Process exited with code {child.returncode}\n"
            if not child.stderr and not child.stdout:
                res += "No output produced\n"
            if child.stderr:
                res += f"STDERR: {child.stderr}\n"
            if child.stdout:
                res += f"STDOUT: {child.stdout}\n"
            return res
        except Exception as e:
            return f"Error: executing Python file: {e}"
