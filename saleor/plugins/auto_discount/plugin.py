"""Plugin para aplicar descontos de promoções automaticamente no checkout."""
from typing import TYPE_CHECKING, Any

from ...plugins.base_plugin import BasePlugin

if TYPE_CHECKING:
    from ...checkout.models import Checkout


class AutoDiscountPlugin(BasePlugin):
    """Aplica descontos de promoções automaticamente quando itens são adicionados."""

    PLUGIN_ID = "bellaflora.auto_discount"
    PLUGIN_NAME = "Auto Discount"
    PLUGIN_DESCRIPTION = "Aplica descontos de promoções automaticamente no checkout"
    DEFAULT_ACTIVE = True

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def checkout_created(
        self,
        checkout: "Checkout",
        previous_value: Any,
        **kwargs
    ) -> Any:
        """Aplica descontos quando o checkout é criado."""
        self._apply_promotion_discounts(checkout)
        return previous_value

    def checkout_updated(
        self,
        checkout: "Checkout",
        previous_value: Any,
        **kwargs
    ) -> Any:
        """Aplica descontos quando o checkout é atualizado."""
        self._apply_promotion_discounts(checkout)
        return previous_value

    def _apply_promotion_discounts(
        self,
        checkout: "Checkout",
    ) -> None:
        """Aplica os preços com desconto nas linhas do checkout."""
        from ...product.models import ProductVariantChannelListing

        for line in checkout.lines.all():
            # Buscar o channel listing da variante
            try:
                channel_listing = ProductVariantChannelListing.objects.get(
                    variant=line.variant,
                    channel=checkout.channel
                )

                # Se há um preço com desconto definido, usar ele
                if (
                    channel_listing.discounted_price_amount
                    and channel_listing.discounted_price_amount < channel_listing.price_amount
                ):
                    # Definir o preço da linha como o preço com desconto
                    line.price_amount = channel_listing.discounted_price_amount
                    line.undiscounted_price_amount = channel_listing.price_amount
                    line.save(update_fields=["price_amount", "undiscounted_price_amount"])
            except ProductVariantChannelListing.DoesNotExist:
                # Se não há listing para este canal, ignorar
                continue
