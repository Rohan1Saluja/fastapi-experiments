# FastAPI Experiments

A small FastAPI project demonstrating a clean separation between server startup, application initialization, and feature-specific routes.

## Architecture

```text
fastapi-experiments/
│
├── api/
│   └── index.py              # Vercel entry point
│
├── routers/
│   ├── main.py               # FastAPI app initialization
│   │
│   └── <feature>/
│       └── routes.py          # Feature-specific API routes
│
├── main.py                   # Local Uvicorn entry point
├── requirements.txt          # Python dependencies
├── vercel.json               # Vercel deployment configuration
└── .gitignore
```

## Request Flow

### Local development

```text
main.py
   │
   ▼
Uvicorn
   │
   ▼
routers/main.py
   │
   ▼
FastAPI app
   │
   ▼
Feature routers
```

Run locally with:

```bash
python main.py
```

### Production / Vercel

```text
Client
   │
   ▼
Vercel
   │
   ▼
api/index.py
   │
   ▼
routers/main.py
   │
   ▼
FastAPI app
   │
   ▼
Feature routers
```

Vercel uses `api/index.py` as the serverless entry point and exposes the FastAPI application.

## Responsibilities

### `main.py`

Local development entry point.

It starts Uvicorn and points it to the FastAPI application:

```text
routers.main:app
```

This file is not used as the Vercel entry point.

### `api/index.py`

Production entry point for Vercel.

It imports and exposes the FastAPI application:

```python
from routers.main import app
```

### `routers/main.py`

Application composition layer.

It:

- Creates the `FastAPI` application.
- Imports feature routers.
- Registers those routers with the application.

Example:

```python
from fastapi import FastAPI

from routers.users.routes import router as users_router

app = FastAPI()

app.include_router(users_router)
```

### `routers/<feature>/routes.py`

Contains HTTP endpoints belonging to a specific feature.

For example:

```text
routers/
├── users/
│   └── routes.py
├── products/
│   └── routes.py
└── orders/
    └── routes.py
```

This keeps feature-specific routes separated as the application grows.

## Development

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it in Git Bash:

```bash
source .venv/Scripts/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Start the development server:

```bash
python main.py
```

The API will be available at:

```text
http://127.0.0.1:8000
```

FastAPI's interactive documentation is available at:

```text
http://127.0.0.1:8000/docs
```

## Deployment

The project is designed to be deployed through GitHub and Vercel.

```text
Local → GitHub → Vercel → FastAPI
```

Pushing changes to the GitHub repository triggers a new Vercel deployment.

## Design Principle

The project keeps three responsibilities separate:

- **Server startup** → `main.py`
- **Application initialization** → `routers/main.py`
- **Feature endpoints** → `routers/<feature>/routes.py`

This makes the project easy to extend without turning a single file into the entire API.
