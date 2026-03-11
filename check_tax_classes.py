#!/usr/bin/env python
"""Script para verificar e criar TaxClass se necessário."""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'saleor.settings')
django.setup()

from saleor.product.models import ProductType
from django.db import connection

def check_tax_classes():
    """Verifica tax classes disponíveis."""
    print("🔍 Verificando TaxClasses...\n")

    # Verificar se a tabela tax_tax_class existe
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public'
            AND table_name LIKE '%tax%'
        """)
        tax_tables = cursor.fetchall()

    print(f"📋 Tabelas relacionadas a tax:")
    for table in tax_tables:
        print(f"   - {table[0]}")

    # Verificar ProductType fields
    print(f"\n📦 Verificando campos de ProductType:")
    pt = ProductType.objects.first()
    if pt:
        print(f"   Campos disponíveis:")
        for field in pt._meta.get_fields():
            print(f"   - {field.name} ({field.get_internal_type() if hasattr(field, 'get_internal_type') else 'relation'})")

    # Tentar importar TaxClass
    try:
        from saleor.tax.models import TaxClass
        tax_classes = TaxClass.objects.all()
        print(f"\n💰 TaxClasses encontradas: {tax_classes.count()}")
        for tc in tax_classes:
            print(f"   - {tc.name} (id: {tc.id})")

        # Se não houver nenhuma, criar uma padrão
        if tax_classes.count() == 0:
            print("\n⚠️  Nenhuma TaxClass encontrada. Criando uma padrão...")
            default_tax = TaxClass.objects.create(
                name="Taxa Padrão",

            )
            print(f"✅ TaxClass criada: {default_tax.name} (id: {default_tax.id})")

    except ImportError as e:
        print(f"\n⚠️  Não foi possível importar TaxClass: {e}")
    except Exception as e:
        print(f"\n❌ Erro: {e}")

if __name__ == '__main__':
    check_tax_classes()
