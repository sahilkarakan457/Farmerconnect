from django.contrib import admin
from .models import Order, Message
class MessageInline(admin.TabularInline):
    model=Message
    extra=0
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display=('id','product','buyer','farmer','quantity','status','created_at')
    list_filter=('status','created_at')
    search_fields=('product__name','buyer__username','farmer__username')
    inlines=[MessageInline]
@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display=('order','sender','receiver','created_at')
    search_fields=('message','sender__username','receiver__username')
