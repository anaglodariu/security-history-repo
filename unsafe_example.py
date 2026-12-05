import subprocess

def execute_command(user_input):
    return subprocess.run(
        user_input,
        shell=True,
        capture_output=True
    )
