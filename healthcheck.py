#!/usr/bin/env python3
"""
Simple health check script to verify Django can start
"""
import os
import sys
import django

# Set Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'saleor.settings')

try:
    print("🔍 Starting health check...")
    print(f"DEBUG={os.environ.get('DEBUG', 'NOT SET')}")
    print(f"SECRET_KEY={'SET' if os.environ.get('SECRET_KEY') else 'NOT SET'}")
    print(f"ALLOWED_HOSTS={os.environ.get('ALLOWED_HOSTS', 'NOT SET')}")
    print(f"ALLOWED_CLIENT_HOSTS={os.environ.get('ALLOWED_CLIENT_HOSTS', 'NOT SET')}")
    print(f"DATABASE_URL={'SET' if os.environ.get('DATABASE_URL') else 'NOT SET'}")
    print(f"RSA_PRIVATE_KEY={'SET' if os.environ.get('RSA_PRIVATE_KEY') else 'NOT SET'}")
    print(f"PORT={os.environ.get('PORT', '8080')}")

    print("\n📦 Setting up Django...")
    django.setup()

    print("✅ Django setup successful!")
    print("🔍 Checking database connection...")

    from django.db import connection
    connection.ensure_connection()

    print("✅ Database connection successful!")
    print("🎉 Health check passed!")
    sys.exit(0)

except Exception as e:
    print(f"❌ Health check failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
