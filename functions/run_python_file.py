import os
import subprocess


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_working_directory = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_directory, file_path))
        # Will be True or False
        valid_target_dir = os.path.commonpath([abs_working_directory, target_dir]) == abs_working_directory
        
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_dir]
        if args:
            command.extend(args)
        subprocess_result = subprocess.run(
            command, capture_output=True,text=True,timeout=30
        )
        output_string = ''

        if subprocess_result.returncode != 0:
            output_string = f"Process exited with code {subprocess_result.returncode}"
        if not subprocess_result.stdout and not subprocess_result.stderr:
            output_string = "No output produced"
        if subprocess_result.stderr:
            output_string = f"STDERR: {subprocess_result.stderr.strip()}"
        if not output_string:
            output_string = f"STDOUT: {subprocess_result.stdout.strip()}"
        return output_string
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a specified Python file relative to the working directory, returning its output as a string",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to execute, relative to the working directory",
                },
                "args": {
                    "type": ["array", "null"],
                    "items": {"type": "string"},
                    "description": "Optional list of arguments to pass to the Python script",
                },
            },
            "required": ["file_path"],
        },
    },
}
