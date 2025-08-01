import subprocess
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel
import uvicorn
import uuid
import os

app = FastAPI()
TMP_DIR = "/tmp/code_exec_sandbox"
os.makedirs(TMP_DIR, exist_ok=True)

class CodeInput(BaseModel):
    language: str
    code: str

language_commands = {
    "python": "python3",
    "javascript": "node",
    "bash": "bash",
    "ruby": "ruby"
}

@app.post("/execute")
async def execute_code(input: CodeInput):
    if input.language not in language_commands:
        raise HTTPException(status_code=400, detail="Unsupported language")

    file_id = str(uuid.uuid4())
    extension = {"python": "py", "javascript": "js", "bash": "sh", "ruby": "rb"}[input.language]
    filename = f"{TMP_DIR}/{file_id}.{extension}"

    with open(filename, "w") as f:
        f.write(input.code)

    try:
        result = subprocess.run([language_commands[input.language], filename],
                                capture_output=True, text=True, timeout=5)
        output = result.stdout + result.stderr
    except Exception as e:
        output = str(e)

    return {"output": output}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000)