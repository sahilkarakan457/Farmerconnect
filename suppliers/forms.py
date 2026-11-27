
from django import forms
from .models import SupplyProduct, SupplyRequest


# ==========================================
# 1. SUPPLIER PRODUCT FORM
# ==========================================

class SupplyProductForm(forms.ModelForm):

    class Meta:
        model = SupplyProduct

        fields = [
            'name',
            'category',
            'description',
            'price',
            'unit',
            'stock',
            'image',
            'is_available',
        ]

        widgets = {
            'description': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Describe your agricultural product'
            }),

            'price': forms.NumberInput(attrs={
                'min': '0',
                'step': '0.01'
            }),

            'stock': forms.NumberInput(attrs={
                'min': '0'
            }),
        }


# ==========================================
# 2. FARMER SUPPLY REQUEST FORM
# ==========================================

class SupplyRequestForm(forms.ModelForm):

    class Meta:
        model = SupplyRequest

        fields = [
            'quantity',
            'customer_name',
            'phone',
            'delivery_address',
            'message',
        ]

        widgets = {
            'quantity': forms.NumberInput(attrs={
                'min': '1',
                'placeholder': 'Enter required quantity'
            }),

            'customer_name': forms.TextInput(attrs={
                'placeholder': 'Enter your full name'
            }),

            'phone': forms.TextInput(attrs={
                'placeholder': 'Enter phone number'
            }),

            'delivery_address': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Enter complete delivery address'
            }),

            'message': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Additional requirements (optional)'
            }),
        }

    def clean_quantity(self):
        quantity = self.cleaned_data.get('quantity')

        if quantity is None or quantity < 1:
            raise forms.ValidationError(
                'Quantity must be at least 1.'
            )

        return quantity
