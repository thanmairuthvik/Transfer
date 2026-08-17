from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import asyncio

app = FastAPI(title="Test Case Script Generator API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class TestCaseRequest(BaseModel):
    test_case: str


class ScriptRequest(BaseModel):
    script: str


@app.get("/")
async def root():
    return {"message": "FastAPI backend is running"}


@app.post("/ingest")
async def ingest(files: list[UploadFile] = File(...)):
    messages = [f"Received {len(files)} file(s)."]

    for file in files:
        await asyncio.sleep(1)
        messages.append(f"Reading file: {file.filename}")

        await asyncio.sleep(1)
        messages.append(f"Successfully ingested: {file.filename}")

    await asyncio.sleep(1)
    messages.append("All files processed successfully.")

    return {"status": "success", "messages": messages}


@app.post("/generate-script")
async def generate_script(request: TestCaseRequest):
    # Dummy delay simulating an LLM/script-generation pipeline.
    await asyncio.sleep(2)

    messages = [
        "Test case received.",
        "Analyzing test case steps...",
        "Generating automation code...",
        "Finalizing generated script...",
    ]

    test_case_repr = repr(request.test_case)

    script = """# Dummy generated script
# Generated from the supplied test case

def test_generated_case():
    print("Starting generated test")

    # TODO: Replace this dummy implementation
    # with your real automation code.

    test_case = TEST_CASE_VALUE

    print("Executing test case...")
    print(test_case)
    print("Test completed successfully")


if __name__ == "__main__":
    test_generated_case()
""".replace("TEST_CASE_VALUE", test_case_repr)

    return {
        "status": "success",
        "messages": messages,
        "script": script,
    }


@app.post("/validate")
async def validate(request: ScriptRequest):
    # Dummy delay simulating validation.
    await asyncio.sleep(2)

    messages = [
        "Script received for validation.",
        "Checking Python syntax...",
        "Checking required test structure...",
        "Validation completed.",
    ]

    # Dummy validation rule.
    valid = "def " in request.script and "print(" in request.script

    return {
        "status": "success",
        "valid": valid,
        "messages": messages,
    }
