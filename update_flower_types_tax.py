#!/usr/bin/env python
"""Script para atualizar ProductTypes de flores com TaxClass."""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'saleor.settings')
django.setup()

from saleor.product.models import ProductType
from saleor.tax.models import TaxClass

def update_flower_product_types():
    """Atualiza ProductTypes de flores com TaxClass."""
    print("🔧 Atualizando ProductTypes de flores...\n")

    # Buscar uma TaxClass padrão (usar Groceries que é mais genérica)
    tax_class = TaxClass.objects.filter(name="Groceries").first()

    if not tax_class:
        print("⚠️  TaxClass 'Groceries' não encontrada, usando a primeira disponível...")
        tax_class = TaxClass.objects.first()

    if not tax_class:
        print("❌ Nenhuma TaxClass encontrada! Não é possível continuar.")
        return

    print(f"📋 Usando TaxClass: {tax_class.name} (id: {tax_class.id})\n")

    # Atualizar os ProductTypes de flores
    flower_types = ProductType.objects.filter(
        slug__in=['flor-simples', 'flor-com-variantes', 'cesta-presente']
    )

    for pt in flower_types:
        old_tax = pt.tax_class
        pt.tax_class = tax_class
        pt.save()

        print(f"✅ Atualizado: {pt.name}")
        print(f"   Slug: {pt.slug}")
        print(f"   Tax Class: {old_tax} → {tax_class.name}")
        print()

    print("🎉 ProductTypes atualizados com sucesso!")

if __name__ == '__main__':
    update_flower_product_types()
