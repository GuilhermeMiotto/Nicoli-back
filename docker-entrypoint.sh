#!/bin/bash
set -e

echo "🚀 Starting Saleor on Railway..."
echo "📋 Environment check:"
echo "  PORT: ${PORT:-8080}"
echo "  ALLOWED_HOSTS: ${ALLOWED_HOSTS:-not set}"
echo "  ALLOWED_CLIENT_HOSTS: ${ALLOWED_CLIENT_HOSTS:-not set}"
echo "  DEBUG: ${DEBUG:-not set}"
echo "  DATABASE_URL: ${DATABASE_URL:+***set***}"
echo "  CELERY_BROKER_URL: ${CELERY_BROKER_URL:+***set***}"

echo ""
echo "🗃️  Running database migrations..."
python manage.py migrate --noinput

echo ""
echo "🔥 Starting uvicorn server..."
exec uvicorn saleor.asgi:application \
    --host=0.0.0.0 \
    --port="${PORT:-8080}" \
    --workers=2 \
    --lifespan=off \
    --ws=none \
    --no-server-header \
    --timeout-keep-alive=35 \
    --timeout-graceful-shutdown=30 \
    --limit-max-requests=10000
