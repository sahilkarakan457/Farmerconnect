from django.contrib import admin
from .models import Product
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display=('name','farmer','category','price','quantity','created_at')
    list_filter=('category','created_at')
    search_fields=('name','farmer__username','description')
