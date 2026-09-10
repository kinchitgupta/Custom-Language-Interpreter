from fastapi import FastAPI
from pydantic import BaseModel
from interpreter import run

app = FastAPI(title="Syntax Sandbox")


class codeRequest(BaseModel):
    code: str

@app.post("/run")
def run_code(request: codeRequest):
    try:
        result = run(request.code)
        return {"result": result}
    except Exception as e:
        return {"error": str(e)}

@app.get("/")
def check():
    return {"status":"Syntax Sandbox backend is running"}
