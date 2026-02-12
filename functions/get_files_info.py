import os


def get_files_info(working_directory, directory="."):
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

    valid_target_dir = (
        os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    )

    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    elif not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    else:
        try:
            res = ""
            for item in os.listdir(target_dir):
                target = os.path.join(target_dir, item)
                res = (
                    res
                    + f"- {item}: file_size={os.path.getsize(target)} bytes, is_dir={os.path.isdir(target)}\n"
                )
            return res
        except Exception:
            return "Error: Failed to list items in directory"
