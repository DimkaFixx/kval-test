from django.contrib import admin
from .models import Order

@admin.register(Order)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer_name', 'product_name', 'quantity', 'order_date', 'status', 'created_at')
    list_filter = ('id', 'product_name')
    search_fields = ('product_name', 'customer_name')