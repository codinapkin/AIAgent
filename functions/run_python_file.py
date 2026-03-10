import os, subprocess

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if target_file[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_file]
        
        if args != None:
            for a in args:
                command.extend(a)

        completed_process = subprocess.run(command, capture_output=True, text=True, timeout=30)
        process_ouput = ""

        if completed_process.returncode != 0:
            process_ouput += f"Process exited with code {completed_process.returncode}\n"
        
        if completed_process.stderr == None and completed_process.stdout == None:
            process_ouput += "No ouput produced\n"

        process_ouput += f"STDOUT: {completed_process.stdout}\nSTDERR: {completed_process.stderr}"

        return process_ouput    
    
    except Exception as e:
        return f"Error: executing Python file: {e}"