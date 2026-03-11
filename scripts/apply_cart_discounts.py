#!/usr/bin/env python
"""
Script para aplicar descontos de promoções nos carrinhos ativos.

Uso:
    docker exec -w /app devcontainer-saleor-1 python scripts/apply_cart_discounts.py
"""
import django
import os
import sys

# Configurar Django
sys.path.insert(0, '/app')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'saleor.settings')
django.setup()

from decimal import Decimal
from django.utils import timezone
from datetime import timedelta
from saleor.checkout.models import Checkout
from saleor.product.models import ProductVariantChannelListing


def apply_discounts_to_checkouts():
    """Aplica descontos de promoções em todos os checkouts ativos."""

    # Buscar checkouts criados nas últimas 24 horas que ainda estão ativos
    cutoff_time = timezone.now() - timedelta(hours=24)
    checkouts = Checkout.objects.filter(
        created_at__gte=cutoff_time
    ).prefetch_related('lines__variant')

    print(f'📊 Encontrados {checkouts.count()} checkouts ativos')

    total_updated = 0
    total_with_discounts = 0

    for checkout in checkouts:
        checkout_updated = False
        has_discount = False

        print(f'\n🛒 Checkout ID: {checkout.pk}')

        for line in checkout.lines.all():
            try:
                # Buscar o preço do canal
                listing = ProductVariantChannelListing.objects.get(
                    variant=line.variant,
                    channel=checkout.channel
                )

                # Verificar se há desconto
                if (listing.discounted_price_amount and
                    listing.discounted_price_amount < listing.price_amount):

                    old_total = line.total_price_gross_amount

                    # Calcular novos valores
                    unit_price = listing.discounted_price_amount
                    undiscounted_unit = listing.price_amount
                    total_price = unit_price * line.quantity
                    undiscounted_total = undiscounted_unit * line.quantity

                    # Atualizar linha do checkout
                    line.total_price_gross_amount = total_price
                    line.total_price_net_amount = total_price  # Simplificado
                    line.save(update_fields=[
                        'total_price_gross_amount',
                        'total_price_net_amount'
                    ])

                    discount = undiscounted_total - total_price
                    percent = (discount / undiscounted_total) * 100

                    print(f'  ✅ {line.variant.product.name}')
                    print(f'     Antes: R$ {old_total}')
                    print(f'     Depois: R$ {total_price}')
                    print(f'     Desconto: R$ {discount} ({percent:.0f}% OFF)')

                    checkout_updated = True
                    has_discount = True

            except ProductVariantChannelListing.DoesNotExist:
                continue

        if checkout_updated:
            # Recalcular total do checkout
            total = sum(
                line.total_price_gross_amount
                for line in checkout.lines.all()
            )

            checkout.total_gross_amount = total
            checkout.total_net_amount = total
            checkout.subtotal_gross_amount = total
            checkout.subtotal_net_amount = total
            checkout.save(update_fields=[
                'total_gross_amount',
                'total_net_amount',
                'subtotal_gross_amount',
                'subtotal_net_amount'
            ])

            print(f'  💰 Total do carrinho atualizado: R$ {total}')
            total_updated += 1

        if has_discount:
            total_with_discounts += 1

    print(f'\n' + '='*60)
    print(f'✅ Resumo:')
    print(f'   Checkouts processados: {checkouts.count()}')
    print(f'   Checkouts atualizados: {total_updated}')
    print(f'   Checkouts com desconto: {total_with_discounts}')
    print('='*60)


if __name__ == '__main__':
    print('🚀 Iniciando aplicação de descontos...\n')
    apply_discounts_to_checkouts()
    print('\n✨ Concluído!')
