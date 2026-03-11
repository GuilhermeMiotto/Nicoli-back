#!/usr/bin/env python
"""Script para verificar configurações de ProductType e possíveis problemas."""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'saleor.settings')
django.setup()

from saleor.product.models import ProductType

def check_product_types():
    """Verifica configurações de ProductTypes."""
    print("🔍 Verificando ProductTypes e seus requisitos...\n")

    product_types = ProductType.objects.all()

    for pt in product_types:
        print(f"📦 {pt.name} (slug: {pt.slug})")
        print(f"   - Tem variantes: {pt.has_variants}")
        print(f"   - É produto físico: {pt.is_shipping_required}")
        print(f"   - É digital: {pt.is_digital}")

        # Verificar atributos obrigatórios do produto
        product_attrs = pt.product_attributes.all()
        required_product_attrs = [attr for attr in product_attrs if attr.value_required]

        if required_product_attrs:
            print(f"   ⚠️  Atributos de produto OBRIGATÓRIOS: {len(required_product_attrs)}")
            for attr in required_product_attrs:
                print(f"      - {attr.name} (slug: {attr.slug})")
        else:
            print(f"   ✅ Nenhum atributo de produto obrigatório")

        # Verificar atributos obrigatórios de variante
        if pt.has_variants:
            variant_attrs = pt.variant_attributes.all()
            required_variant_attrs = [attr for attr in variant_attrs if attr.value_required]

            if required_variant_attrs:
                print(f"   ⚠️  Atributos de variante OBRIGATÓRIOS: {len(required_variant_attrs)}")
                for attr in required_variant_attrs:
                    print(f"      - {attr.name} (slug: {attr.slug})")
            else:
                print(f"   ✅ Nenhum atributo de variante obrigatório")

        print()

if __name__ == '__main__':
    check_product_types()
