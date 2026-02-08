## Quick Start — Run the project locally

Prerequisites:
- Python 3.8+ installed
- Git (optional)

1. Create and activate a virtual environment:
```sh
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows (PowerShell)
.venv\Scripts\Activate.ps1
```

2. Install dependencies:
```sh
pip install -r requirements.txt
```

3. Run the API (development mode):
```sh
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
Open http://localhost:8000/docs to view the OpenAPI docs (the root `/` redirects to `/docs`).

4. Run tests:
```sh
pytest -q
```

5. Run in Docker (optional):
```sh
docker build -t weather-api .
docker run -p 8000:8000 weather-api
```

6. Devcontainer / Codespaces:
- The repository contains a devcontainer configuration at [.devcontainer/devcontainer.json](.devcontainer/devcontainer.json) that starts the app with uvicorn on port 8000.

Notes:
- The FastAPI app object is defined as [`main.app`](main.py).
- Historical data is in [weather.json](weather.json).
- Tests live in [test_main.py](test_main.py).