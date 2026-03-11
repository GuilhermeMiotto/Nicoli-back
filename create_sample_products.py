#!/usr/bin/env python
"""Script para criar produtos de amostra para teste da busca."""
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "saleor.settings")
django.setup()

from decimal import Decimal
from saleor.product.models import Product, ProductType, Category, ProductChannelListing
from saleor.channel.models import Channel

# Pegar o canal padrão e o ProductType
channel = Channel.objects.get(slug="default-channel")
product_type = ProductType.objects.filter(slug__in=["flor-simples", "flor-com-variantes"]).first()

if not product_type:
    print("❌ ProductType não encontrado. Execute create_flower_product_types.py primeiro.")
    exit(1)

# Produtos para criar
products_data = [
    {
        "name": "Rosa Vermelha",
        "slug": "rosa-vermelha",
        "description": "Lindas rosas vermelhas frescas, símbolo de amor e paixão",
        "category_slug": "rosas",
        "price": "15.00"
    },
    {
        "name": "Rosa Branca",
        "slug": "rosa-branca",
        "description": "Rosas brancas elegantes, perfeitas para casamentos",
        "category_slug": "rosas",
        "price": "15.00"
    },
    {
        "name": "Lírio Laranja",
        "slug": "lirio-laranja",
        "description": "Lírios laranjas vibrantes com perfume delicado",
        "category_slug": "lirios",
        "price": "22.00"
    },
    {
        "name": "Girassol Grande",
        "slug": "girassol-grande",
        "description": "Girassóis radiantes que trazem alegria e calor",
        "category_slug": "girassois",
        "price": "18.00"
    },
    {
        "name": "Margarida Branca",
        "slug": "margarida-branca",
        "description": "Margaridas brancas delicadas, símbolo de pureza",
        "category_slug": "margaridas",
        "price": "8.00"
    },
    {
        "name": "Orquídea Phalaenopsis",
        "slug": "orquidea-phalaenopsis",
        "description": "Orquídea elegante de longa duração",
        "category_slug": "orquideas",
        "price": "45.00"
    },
    {
        "name": "Cravo Rosa",
        "slug": "cravo-rosa",
        "description": "Cravos rosa delicados com perfume suave",
        "category_slug": "cravos",
        "price": "10.00"
    },
    {
        "name": "Gérbera Laranja",
        "slug": "gerbera-laranja",
        "description": "Gérberas laranja vibrantes que iluminam qualquer ambiente",
        "category_slug": "gerberas",
        "price": "14.00"
    },
    {
        "name": "Antúrio Vermelho",
        "slug": "anturio-vermelho",
        "description": "Antúrios vermelhos exóticos de longa duração",
        "category_slug": "anturios",
        "price": "28.00"
    }
]

created_count = 0
for data in products_data:
    try:
        category = Category.objects.filter(slug=data["category_slug"]).first()
        if not category:
            print(f"⚠️  Categoria {data['category_slug']} não encontrada, pulando {data['name']}")
            continue

        product, created = Product.objects.get_or_create(
            slug=data["slug"],
            defaults={
                "name": data["name"],
                "product_type": product_type,
                "category": category,
                "description": data["description"],
            }
        )

        if created:
            # Criar listing no canal com preço - usando create ao invés de get_or_create
            ProductChannelListing.objects.create(
                product=product,
                channel=channel,
                is_published=True,
                visible_in_listings=True,
                currency="BRL",
            )
            created_count += 1
            print(f"✅ Criado: {data['name']} - R$ {data['price']}")
        else:
            print(f"⏭️  Já existe: {data['name']}")

    except Exception as e:
        print(f"❌ Erro ao criar {data['name']}: {e}")
        import traceback
        traceback.print_exc()

print(f"\n🎉 {created_count} produtos criados com sucesso!")
print(f"📊 Total de produtos no sistema: {Product.objects.count()}")

