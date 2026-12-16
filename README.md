# Secret Santa

[![CI](https://github.com/WojciechSzade/Secret-Santa-Site/actions/workflows/ci.yml/badge.svg?branch=develop)](https://github.com/WojciechSzade/Secret-Santa-Site/actions/workflows/ci.yml)

Everyone in the group draws one person to buy a gift for, and the giver stays a secret until the presents are opened. This app does the drawing and emails each person their match, so nobody, not even the organizer, ever sees who got whom.

> 🚧 **Work in progress.** The foundations are in place; the Secret Santa features come next.
> The original (deprecated) server-rendered Django version lives on the [`legacy`](https://github.com/WojciechSzade/Secret-Santa-Site/tree/legacy) branch.

## Stack

|                    |                                                                                                                             |
| ------------------ | --------------------------------------------------------------------------------------------------------------------------- |
| **Backend**        | Python 3.14, FastAPI, Pydantic, SQLAlchemy 2 (async), Alembic · uv, ruff, mypy (strict), pytest + testcontainers            |
| **Frontend**       | React 19, TypeScript 7, Vite, React Router, TanStack Query, Tailwind CSS · oxlint, Prettier, Vitest + Testing Library + MSW |
| **Database**       | PostgreSQL 18                                                                                                               |
| **Infrastructure** | Docker, Docker Compose, GitHub Actions, GitHub Container Registry                                                           |

**Why this shape:**

- **FastAPI, not Django.** The UI lives in React and there are no user accounts, so Django's templates, forms, admin and auth would sit unused.
- **Typed end to end.** FastAPI generates an OpenAPI schema from Pydantic models. [Orval](https://orval.dev) turns it into a typed TanStack Query client, and CI fails if the client drifts from the API.
- **A real database in tests.** Integration tests run against PostgreSQL in Docker, not SQLite.

## Run it

You need Docker.

```sh
cp .env.example .env
docker compose up --build
```

Open <http://localhost:8080> (`APP_PORT` in `.env`). The API docs are at `/api/docs`.

While coding, add `--watch`: backend changes are synced and the server restarts, and frontend changes trigger a rebuild.

## Test and lint

Integration tests start their own PostgreSQL, so Docker must be running.

```sh
cd backend
uv run pytest        # tests
uv run ruff check    # lint
uv run mypy .        # types

cd frontend
npm test             # tests (watch mode)
npm run lint
npm run typecheck
```

After changing the API, regenerate the frontend client with `npm run generate:api` (in `frontend/`).

## Project structure

```
├── backend/
│   ├── app/
│   │   ├── api/            # HTTP endpoints (routers)
│   │   ├── models/         # SQLAlchemy models
│   │   ├── config.py       # settings from environment variables
│   │   ├── db.py           # engine and per-request session
│   │   └── main.py         # FastAPI app
│   ├── migrations/         # Alembic migrations
│   ├── tests/              # unit/ (no I/O) and integration/ (real PostgreSQL)
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── api/            # generated API client (do not edit)
│   │   ├── features/       # UI features with their components and tests
│   │   ├── layouts/        # page shells
│   │   ├── pages/          # route-level components
│   │   └── routes.tsx      # route configuration
│   ├── nginx.conf          # serves the app, proxies /api to the backend
│   └── Dockerfile
├── compose.yaml            # db, migrations, backend, frontend
└── .github/workflows/      # CI
```

## Workflow

| Branch    | Role                                                               |
| --------- | ------------------------------------------------------------------ |
| `develop` | Default branch. Feature branches merge here through pull requests. |
| `main`    | Production. Only accepts pull requests from `develop`.             |
| `legacy`  | The old Django app, frozen.                                        |

Every pull request runs checks (lint, formatting, types), then tests, then builds the Docker images. Merging to `main` publishes the images to GitHub Container Registry.
