#!/usr/bin/env python
"""Script para criar categorias e subcategorias no Saleor/BellaFlora"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'saleor.settings')
django.setup()

from saleor.product.models import Category
from django.utils.text import slugify

# Estrutura de categorias
CATEGORIES = {
    "Tipos de Flores": [
        "Rosas",
        "Orquídeas",
        "Cravos",
        "Margaridas",
        "Violetas",
        "Antúrios",
        "Gérberas",
        "Crisântemos",
        "Flores do Campo",
        "Lírios",
        "Girassóis",
        "Flor da Fortuna",
        "Lisianthus",
        "Astromélias",
        "Begônias",
        "Ciclames",
        "Flores Mistas"
    ],
    "Buquês": [
        "Buquê de Rosas",
        "Buquê de Girassóis",
        "Buquê de Lírios",
        "Buquê de Flores do Campo",
        "Buquê de Margaridas",
        "Buquê de Astromélias",
        "Buquê de Gérberas",
        "Buquê de Flores Mistas"
    ],
    "Flores em Vaso": [
        "Vasos de Orquídeas",
        "Vasos de Girassóis",
        "Vasos de Rosas",
        "Vasos de Violetas",
        "Vasos de Margaridas",
        "Vasos de Antúrios",
        "Vasos de Begônias",
        "Vasos de Gérberas",
        "Vasos de Flores do Campo",
        "Vasos de Ciclames",
        "Vasos de Flor da Fortuna",
        "Vasos de Flores Mistas"
    ],
    "Arranjos de Flores": [
        "Arranjos de Rosas",
        "Arranjos de Lírios",
        "Arranjos de Flores do Campo",
        "Arranjos de Margaridas",
        "Arranjos de Gérberas",
        "Arranjos de Astromélias",
        "Arranjos de Crisântemos",
        "Arranjos de Cravos",
        "Arranjos de Lisianthus",
        "Arranjos de Girassol",
        "Arranjos de Flores Mistas"
    ],
    "Cestas para Presentes": [
        "Cestas de Chocolate",
        "Cestas de Frutas",
        "Cestas de Cerveja",
        "Cesta de Café da Manhã",
        "Cestas de Flores",
        "Cestas de Vinho",
        "Cestas de Café da Tarde",
        "Cestas com Urso de Pelúcia",
        "Cestas com Champagne",
        "Kits de Beleza",
        "Cesta para Namorado",
        "Cestas de Doces"
    ]
}

def create_categories():
    """Cria todas as categorias e subcategorias"""
    print("🌸 Criando categorias BellaFlora...\n")

    for parent_name, subcategories in CATEGORIES.items():
        # Criar categoria pai
        parent_slug = slugify(parent_name)
        parent_category, created = Category.objects.get_or_create(
            slug=parent_slug,
            defaults={'name': parent_name}
        )

        if created:
            print(f"✅ Criada categoria: {parent_name}")
        else:
            print(f"ℹ️  Categoria já existe: {parent_name}")

        # Criar subcategorias
        for subcat_name in subcategories:
            subcat_slug = slugify(subcat_name)
            subcategory, sub_created = Category.objects.get_or_create(
                slug=subcat_slug,
                defaults={
                    'name': subcat_name,
                    'parent': parent_category
                }
            )

            if sub_created:
                print(f"   ├─ {subcat_name}")
            else:
                # Atualizar parent caso já exista mas sem parent
                if not subcategory.parent:
                    subcategory.parent = parent_category
                    subcategory.save()
                    print(f"   ├─ {subcat_name} (atualizada)")

        print()

    print("🎉 Todas as categorias foram criadas com sucesso!")
    print(f"\n📊 Total: {len(CATEGORIES)} categorias principais")
    total_subs = sum(len(subs) for subs in CATEGORIES.values())
    print(f"📊 Total: {total_subs} subcategorias")

if __name__ == '__main__':
    create_categories()
