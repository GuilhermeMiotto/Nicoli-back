#!/bin/bash
export ALLOWED_CLIENT_HOSTS="*.railway.app,nicoliflores.com.br"
export ALLOWED_HOSTS="*.railway.app,nicoliflores.com.br"
export SECRET_KEY="40JDtlqhxD27-5tfVvXjLmUaJ4VxcChN_iWLdyjAC5e7u2dXVmTJyodT4k1J0A5VXl0"
export DEBUG="False"
export PORT="8080"
export DATABASE_URL="postgres://saleor:saleor@localhost:5432/saleor"

echo "Testing Django startup with production settings..."
python3 manage.py check --deploy
