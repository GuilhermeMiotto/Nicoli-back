#!/usr/bin/env python
"""Script para criar ProductType específico para flores."""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'saleor.settings')
django.setup()

from saleor.product.models import ProductType
from django.utils.text import slugify

def create_flower_product_types():
    """Cria ProductTypes para produtos de flores."""
    print("🌸 Criando ProductTypes para BellaFlora...\n")

    # ProductType para produtos simples de flores (sem variantes)
    flower_simple, created = ProductType.objects.get_or_create(
        slug="flor-simples",
        defaults={
            'name': "Flor Simples",
            'has_variants': False,
            'is_shipping_required': True,
            'is_digital': False,
            'weight': 0.5  # peso padrão em kg
        }
    )

    if created:
        print(f"✅ Criado: {flower_simple.name}")
        print(f"   - Slug: {flower_simple.slug}")
        print(f"   - Tem variantes: Não")
        print(f"   - Requer envio: Sim")
    else:
        print(f"ℹ️  Já existe: {flower_simple.name}")

    print()

    # ProductType para produtos com variantes (tamanho, cor, etc)
    flower_variant, created = ProductType.objects.get_or_create(
        slug="flor-com-variantes",
        defaults={
            'name': "Flor com Variantes",
            'has_variants': True,
            'is_shipping_required': True,
            'is_digital': False,
            'weight': 0.5
        }
    )

    if created:
        print(f"✅ Criado: {flower_variant.name}")
        print(f"   - Slug: {flower_variant.slug}")
        print(f"   - Tem variantes: Sim")
        print(f"   - Requer envio: Sim")
    else:
        print(f"ℹ️  Já existe: {flower_variant.name}")

    print()

    # ProductType para cestas de presentes
    gift_basket, created = ProductType.objects.get_or_create(
        slug="cesta-presente",
        defaults={
            'name': "Cesta de Presente",
            'has_variants': False,
            'is_shipping_required': True,
            'is_digital': False,
            'weight': 1.5
        }
    )

    if created:
        print(f"✅ Criado: {gift_basket.name}")
        print(f"   - Slug: {gift_basket.slug}")
        print(f"   - Tem variantes: Não")
        print(f"   - Requer envio: Sim")
    else:
        print(f"ℹ️  Já existe: {gift_basket.name}")

    print("\n" + "="*50)
    print("🎉 ProductTypes para flores criados com sucesso!")
    print("\n💡 Use 'Flor Simples' para produtos sem variantes")
    print("💡 Use 'Flor com Variantes' para produtos com tamanhos/cores")
    print("💡 Use 'Cesta de Presente' para cestas")

if __name__ == '__main__':
    create_flower_product_types()
