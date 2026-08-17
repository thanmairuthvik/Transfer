# FastAPI Test Case → Script Generator

## Run

```bash
python -m venv venv
```

Windows:
```bash
venv\Scripts\activate
```

Install:
```bash
pip install -r requirements.txt
```

Start:
```bash
uvicorn main:app --reload
```

Then open `index.html`.

FastAPI:
http://127.0.0.1:8000

Swagger:
http://127.0.0.1:8000/docs

## Endpoints

- POST `/ingest` — dummy file ingestion with delays
- POST `/generate-script` — dummy script generation with delays
- POST `/validate` — dummy validation with delays

The frontend displays the returned messages progressively in the Live Status panel.
