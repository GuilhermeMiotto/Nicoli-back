from django.contrib import admin
from .models import CustomerCounter, Coupon


@admin.register(CustomerCounter)
class CustomerCounterAdmin(admin.ModelAdmin):
    list_display = ("counter_name", "count", "last_updated")
    readonly_fields = ("last_updated",)


@admin.register(Coupon)
class CouponAdmin(admin.ModelAdmin):
    list_display = (
        "code",
        "discount_type",
        "discount_value",
        "min_purchase_amount",
        "is_active",
        "is_first_purchase_only",
        "current_uses",
        "max_uses",
    )
    list_filter = ("is_active", "discount_type", "is_first_purchase_only", "occasion")
    search_fields = ("code", "description", "occasion")
    readonly_fields = ("current_uses", "created_at", "updated_at")

    fieldsets = (
        ("Informações Básicas", {
            "fields": ("code", "description", "occasion")
        }),
        ("Desconto", {
            "fields": ("discount_type", "discount_value", "max_discount_amount")
        }),
        ("Restrições", {
            "fields": ("min_purchase_amount", "is_first_purchase_only")
        }),
        ("Validade", {
            "fields": ("valid_from", "valid_until")
        }),
        ("Limites de Uso", {
            "fields": ("max_uses", "current_uses", "max_uses_per_user")
        }),
        ("Status", {
            "fields": ("is_active", "created_at", "updated_at")
        }),
    )
