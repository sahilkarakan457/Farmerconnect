from django.contrib import admin
from .models import Payment
@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display=('id','order','payer','amount','status','created_at')
    list_filter=('status',)
    search_fields=('payer__username','provider_order_id','provider_payment_id')
