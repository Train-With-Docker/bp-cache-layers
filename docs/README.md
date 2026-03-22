# Cache & Layers - Developer Documentation

## Architecture

This is a simple Flask application used to demonstrate Docker layer caching and optimization best practices.

## Endpoints

| Route        | Method | Description          |
| ------------ | ------ | -------------------- |
| `/`          | GET    | Welcome page         |
| `/health`    | GET    | Health check (JSON)  |
| `/api/info`  | GET    | Application info     |

## Running Locally

```bash
pip install -r requirements.txt
python app.py
```

## Running Tests

```bash
python -m pytest tests/
```
