#!/usr/bin/env python
"""Script para testar criação de produto e identificar erros."""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'saleor.settings')
django.setup()

from saleor.product.models import Product, ProductType, Category
from saleor.channel.models import Channel
from decimal import Decimal

def test_product_creation():
    """Testa a criação de um produto simples."""
    print("🧪 Testando criação de produto...\n")
    
    # Verificar se existe ProductType
    product_types = ProductType.objects.all()
    print(f"📦 ProductTypes disponíveis: {product_types.count()}")
    for pt in product_types[:5]:
        print(f"   - {pt.name} (slug: {pt.slug})")
    
    # Verificar categorias
    categories = Category.objects.filter(parent__isnull=False)
    print(f"\n📁 Categorias disponíveis: {categories.count()}")
    for cat in categories[:5]:
        print(f"   - {cat.name} (parent: {cat.parent.name if cat.parent else 'N/A'})")
    
    # Verificar canais
    channels = Channel.objects.all()
    print(f"\n📺 Canais disponíveis: {channels.count()}")
    for ch in channels:
        print(f"   - {ch.name} (slug: {ch.slug}, currency: {ch.currency_code})")
    
    print("\n" + "="*50)
    
    # Tentar criar um produto de teste
    if product_types.exists() and categories.exists():
        try:
            product_type = product_types.first()
            category = categories.first()
            
            print(f"\n✨ Criando produto de teste...")
            print(f"   ProductType: {product_type.name}")
            print(f"   Categoria: {category.name}")
            
            product = Product.objects.create(
                name="Teste - Buquê de Rosas",
                slug="teste-buque-de-rosas",
                product_type=product_type,
                category=category
            )
            
            print(f"✅ Produto criado com sucesso! ID: {product.id}")
            print(f"   Nome: {product.name}")
            print(f"   Slug: {product.slug}")
            
            # Limpar o produto de teste
            product.delete()
            print("🧹 Produto de teste removido")
            
        except Exception as e:
            print(f"❌ Erro ao criar produto: {type(e).__name__}")
            print(f"   Mensagem: {str(e)}")
            import traceback
            traceback.print_exc()
    else:
        print("⚠️  Faltam ProductTypes ou Categorias para criar produto")

if __name__ == '__main__':
    test_product_creation()
