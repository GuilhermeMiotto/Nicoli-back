import json
from decimal import Decimal
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import CustomerCounter, Coupon


@csrf_exempt
@require_http_methods(["GET"])
def get_customer_count(request):
    """Retorna o contador atual de clientes atendidos."""
    count = CustomerCounter.get_count()
    return JsonResponse({
        "count": count,
        "formatted": f"{count:,}".replace(",", ".")
    })


@csrf_exempt
@require_http_methods(["POST"])
def increment_customer_count(request):
    """Incrementa o contador de clientes atendidos."""
    new_count = CustomerCounter.increment()
    return JsonResponse({
        "count": new_count,
        "formatted": f"{new_count:,}".replace(",", ".")
    })


@csrf_exempt
@require_http_methods(["POST"])
def validate_coupon(request):
    """Valida um cupom e retorna informações de desconto."""
    try:
        data = json.loads(request.body)
        code = data.get("code", "").strip().upper()
        cart_total = Decimal(str(data.get("cart_total", 0)))

        if not code:
            return JsonResponse({"error": "Código do cupom é obrigatório"}, status=400)

        try:
            coupon = Coupon.objects.get(code=code)
        except Coupon.DoesNotExist:
            return JsonResponse({"error": "Cupom não encontrado"}, status=404)

        # Validar cupom
        is_valid, message = coupon.is_valid()
        if not is_valid:
            return JsonResponse({"error": message}, status=400)

        # Calcular desconto
        discount, error = coupon.calculate_discount(cart_total)
        if error:
            return JsonResponse({"error": error}, status=400)

        return JsonResponse({
            "valid": True,
            "code": coupon.code,
            "description": coupon.description,
            "discount_type": coupon.discount_type,
            "discount_value": float(coupon.discount_value),
            "discount_amount": float(discount),
            "min_purchase": float(coupon.min_purchase_amount),
            "occasion": coupon.occasion,
        })

    except json.JSONDecodeError:
        return JsonResponse({"error": "JSON inválido"}, status=400)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)


@csrf_exempt
@require_http_methods(["POST"])
def apply_coupon(request):
    """Aplica um cupom (incrementa contador de uso)."""
    try:
        data = json.loads(request.body)
        code = data.get("code", "").strip().upper()

        try:
            coupon = Coupon.objects.get(code=code)
            coupon.use_coupon()
            return JsonResponse({"success": True, "current_uses": coupon.current_uses})
        except Coupon.DoesNotExist:
            return JsonResponse({"error": "Cupom não encontrado"}, status=404)

    except json.JSONDecodeError:
        return JsonResponse({"error": "JSON inválido"}, status=400)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)


@csrf_exempt
@require_http_methods(["GET"])
def get_active_coupons(request):
    """Lista todos os cupons ativos."""
    coupons = Coupon.objects.filter(is_active=True)
    coupon_list = []

    for coupon in coupons:
        is_valid, _ = coupon.is_valid()
        if is_valid:
            discount_display = f"{coupon.discount_value}%" if coupon.discount_type == "percentage" else f"R$ {coupon.discount_value}"
            coupon_list.append({
                "code": coupon.code,
                "description": coupon.description,
                "discount": discount_display,
                "occasion": coupon.occasion,
                "min_purchase": float(coupon.min_purchase_amount),
            })

    return JsonResponse({"coupons": coupon_list})
