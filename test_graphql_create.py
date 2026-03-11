#!/usr/bin/env python
"""Script para testar criação de produto via GraphQL API."""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'saleor.settings')
django.setup()

from saleor.product.models import ProductType, Category
from saleor.channel.models import Channel
import json

def test_graphql_product_creation():
    """Simula a criação de produto via GraphQL."""
    print("🧪 Testando criação de produto via GraphQL...\n")

    # Buscar dados necessários
    product_types = ProductType.objects.all()
    categories = Category.objects.filter(parent__isnull=False)
    channels = Channel.objects.all()

    print(f"📦 ProductTypes disponíveis:")
    for pt in product_types:
        print(f"   - {pt.name} (id: {pt.id}, slug: {pt.slug})")
        print(f"     has_variants: {pt.has_variants}")

        # Verificar atributos obrigatórios
        product_attrs = pt.product_attributes.all()
        required = [a for a in product_attrs if a.value_required]
        if required:
            print(f"     ⚠️  Atributos obrigatórios: {[a.name for a in required]}")

        # Verificar se precisa de peso
        print(f"     is_shipping_required: {pt.is_shipping_required}")
        print(f"     weight: {pt.weight if hasattr(pt, 'weight') else 'N/A'}")

    print(f"\n📺 Canais:")
    for ch in channels:
        print(f"   - {ch.name} (id: {ch.id}, slug: {ch.slug})")

    print(f"\n📁 Algumas categorias:")
    for cat in categories[:10]:
        print(f"   - {cat.name} (id: {cat.id}, parent: {cat.parent.name})")

    # Testar com o novo ProductType de flores
    flower_type = ProductType.objects.filter(slug='flor-simples').first()
    if flower_type:
        print(f"\n✨ Testando com ProductType: {flower_type.name}")
        print(f"   ID: {flower_type.id}")
        print(f"   Slug: {flower_type.slug}")
        print(f"   Has variants: {flower_type.has_variants}")

        # Verificar campos obrigatórios
        print(f"\n🔍 Campos do ProductType:")
        print(f"   - kind: {flower_type.kind if hasattr(flower_type, 'kind') else 'N/A'}")
        print(f"   - is_shipping_required: {flower_type.is_shipping_required}")
        print(f"   - is_digital: {flower_type.is_digital}")
        print(f"   - weight: {flower_type.weight if hasattr(flower_type, 'weight') else 'N/A'}")
        print(f"   - tax_class: {flower_type.tax_class if hasattr(flower_type, 'tax_class') else 'N/A'}")
    else:
        print("⚠️  ProductType 'flor-simples' não encontrado")

if __name__ == '__main__':
    test_graphql_product_creation()
