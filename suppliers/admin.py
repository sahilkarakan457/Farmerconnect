from django.contrib import admin
from .models import SupplyProduct
@admin.register(SupplyProduct)
class SupplyProductAdmin(admin.ModelAdmin):
    list_display=('name','supplier','category','price','stock','is_available')
    list_filter=('category','is_available')
    search_fields=('name','supplier__username')
