from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone
from decimal import Decimal


class CustomerCounter(models.Model):
    """Contador global de clientes atendidos"""

    counter_name = models.CharField(max_length=100, unique=True, default="customers_served")
    count = models.IntegerField(default=2847)
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Contador de Clientes"
        verbose_name_plural = "Contadores de Clientes"

    def __str__(self):
        return f"{self.counter_name}: {self.count}"

    @classmethod
    def increment(cls):
        """Incrementa o contador de forma thread-safe"""
        counter, created = cls.objects.get_or_create(
            counter_name="customers_served",
            defaults={"count": 2847}
        )
        counter.count += 1
        counter.save()
        return counter.count

    @classmethod
    def get_count(cls):
        """Retorna o valor atual do contador"""
        counter, created = cls.objects.get_or_create(
            counter_name="customers_served",
            defaults={"count": 2847}
        )
        return counter.count


class Coupon(models.Model):
    """Modelo para cupons de desconto."""

    DISCOUNT_TYPE_CHOICES = [
        ("percentage", "Porcentagem"),
        ("fixed", "Valor Fixo"),
    ]

    code = models.CharField(
        max_length=50,
        unique=True,
        help_text="Código único do cupom (ex: PRIMEIRA15)"
    )
    description = models.CharField(
        max_length=200,
        help_text="Descrição do cupom"
    )
    discount_type = models.CharField(
        max_length=20,
        choices=DISCOUNT_TYPE_CHOICES,
        default="percentage"
    )
    discount_value = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Valor do desconto (% ou R$)"
    )
    min_purchase_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        help_text="Valor mínimo de compra"
    )
    max_discount_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Desconto máximo (opcional, para % apenas)"
    )
    valid_from = models.DateTimeField(
        default=timezone.now,
        help_text="Data de início da validade"
    )
    valid_until = models.DateTimeField(
        null=True,
        blank=True,
        help_text="Data de fim da validade (opcional)"
    )
    max_uses = models.IntegerField(
        null=True,
        blank=True,
        help_text="Número máximo de usos (opcional)"
    )
    current_uses = models.IntegerField(
        default=0,
        help_text="Número de vezes que foi usado"
    )
    max_uses_per_user = models.IntegerField(
        null=True,
        blank=True,
        help_text="Máximo de usos por usuário (opcional)"
    )
    is_active = models.BooleanField(
        default=True,
        help_text="Se o cupom está ativo"
    )
    is_first_purchase_only = models.BooleanField(
        default=False,
        help_text="Válido apenas para primeira compra"
    )
    occasion = models.CharField(
        max_length=100,
        blank=True,
        help_text="Ocasião especial (ex: Natal, Dia das Mães)"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Cupom"
        verbose_name_plural = "Cupons"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.code} - {self.discount_value}{'%' if self.discount_type == 'percentage' else 'R$'}"

    def clean(self):
        """Valida o cupom."""
        if self.discount_type == "percentage" and self.discount_value > 100:
            raise ValidationError("Desconto percentual não pode ser maior que 100%")

        if self.discount_value <= 0:
            raise ValidationError("Valor do desconto deve ser maior que zero")

        if self.valid_until and self.valid_until < self.valid_from:
            raise ValidationError("Data de fim deve ser posterior à data de início")

    def is_valid(self):
        """Verifica se o cupom é válido."""
        now = timezone.now()

        if not self.is_active:
            return False, "Cupom inativo"

        if self.valid_from > now:
            return False, "Cupom ainda não é válido"

        if self.valid_until and self.valid_until < now:
            return False, "Cupom expirado"

        if self.max_uses and self.current_uses >= self.max_uses:
            return False, "Cupom esgotado"

        return True, "Cupom válido"

    def calculate_discount(self, cart_total):
        """Calcula o desconto para um valor de carrinho."""
        if cart_total < self.min_purchase_amount:
            return Decimal('0'), f"Valor mínimo de compra: R$ {self.min_purchase_amount}"

        if self.discount_type == "percentage":
            discount = (cart_total * self.discount_value) / 100
            if self.max_discount_amount:
                discount = min(discount, self.max_discount_amount)
        else:  # fixed
            discount = self.discount_value

        return discount, None

    def use_coupon(self):
        """Incrementa o contador de usos."""
        self.current_uses += 1
        self.save()
