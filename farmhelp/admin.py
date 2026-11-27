from django.contrib import admin
from .models import CropConsultation
@admin.register(CropConsultation)
class CropConsultationAdmin(admin.ModelAdmin):
    list_display=('crop','user','location','created_at')
    search_fields=('crop','user__username','issue')
