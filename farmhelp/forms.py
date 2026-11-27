from django import forms
from .models import CropConsultation
class CropConsultationForm(forms.ModelForm):
    class Meta:
        model=CropConsultation
        fields=['crop','issue','location']
        widgets={'issue':forms.Textarea(attrs={'rows':5,'placeholder':'Describe symptoms, affected plant parts, duration and recent weather...'}),'location':forms.TextInput(attrs={'placeholder':'Village / district'})}
