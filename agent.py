import os
import subprocess
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

_api_key = os.environ.get("GEMINI_API_KEY")
if not _api_key:
    raise EnvironmentError(
        "GEMINI_API_KEY is not set. "
        "Copy .env.example to .env and add your Gemini API key."
    )

genai.configure(api_key=_api_key)

_model = genai.GenerativeModel("gemini-pro")

_SYSTEM_PROMPT = (
    "You are a helpful assistant that translates natural language instructions "
    "into safe, single-line bash commands. "
    "Reply with ONLY the bash command and nothing else. "
    "Do not include markdown, explanation, or code fences."
)


def interpret_command(user_input: str) -> str:
    """Use Gemini to convert a natural language request into a bash command."""
    response = _model.generate_content(f"{_SYSTEM_PROMPT}\n\nInstruction: {user_input}")
    return response.text.strip()


def execute_command(command: str, timeout: int = 30) -> dict:
    """Execute a bash command and return stdout, stderr, and return code."""
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        return {
            "command": command,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "returncode": result.returncode,
        }
    except subprocess.TimeoutExpired:
        return {
            "command": command,
            "stdout": "",
            "stderr": f"Command timed out after {timeout} seconds.",
            "returncode": -1,
        }
    except Exception as exc:
        return {
            "command": command,
            "stdout": "",
            "stderr": str(exc),
            "returncode": -1,
        }


def run(user_input: str) -> dict:
    """Interpret a natural language instruction and execute the resulting command."""
    command = interpret_command(user_input)
    return execute_command(command)


if __name__ == "__main__":
    import sys

    user_input = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else input("Enter instruction: ")
    output = run(user_input)
    print(f"Command : {output['command']}")
    print(f"stdout  : {output['stdout']}")
    print(f"stderr  : {output['stderr']}")
    print(f"Exit    : {output['returncode']}")
