# MITC Hub API

## Run

```sh
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.txt  # Windows
.venv/bin/python -m pip install -r requirements.txt          # POSIX
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## Schema

Set `DATABASE_URL` to the Neon PostgreSQL connection string, including `sslmode=require`, then run:

```sh
python scripts/apply_schema.py
```

Use `TEST_DATABASE_URL` for any destructive integration/concurrency tests; never point test setup at production.

## Deployment

Nginx remains unchanged in this change. When deploying this service, update the API upstream in `nginx-conf/nginx-prod.conf` and `nginx-conf/nginx-staging.conf` from the current `http-server` port `3002` to the FastAPI service on `8000`.
