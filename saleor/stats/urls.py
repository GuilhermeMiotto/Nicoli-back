from django.urls import path
from . import views

app_name = "stats"

urlpatterns = [
    path("customer-count/", views.get_customer_count, name="get_customer_count"),
    path("customer-count/increment/", views.increment_customer_count, name="increment_customer_count"),
    path("coupons/validate/", views.validate_coupon, name="validate_coupon"),
    path("coupons/apply/", views.apply_coupon, name="apply_coupon"),
    path("coupons/active/", views.get_active_coupons, name="get_active_coupons"),
]
