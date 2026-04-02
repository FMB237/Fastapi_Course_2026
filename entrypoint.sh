#!/bin/bash
set -e

echo "Waiting for database..."
python -c "
from auth.auth_table import sync_auth_users_schema
sync_auth_users_schema()
"

echo "Starting application..."
exec uvicorn auth.main:app --host 0.0.0.0 --port 8000
