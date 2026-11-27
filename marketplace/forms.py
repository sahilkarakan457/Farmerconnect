
from django import forms
from .models import Product


class ProductForm(forms.ModelForm):

    price = forms.DecimalField(
        min_value=0.01,
        max_digits=10,
        decimal_places=2,
        error_messages={
            'min_value': 'Price must be greater than zero.'
        }
    )

    quantity = forms.IntegerField(
        min_value=0,
        error_messages={
            'min_value': 'Stock quantity cannot be negative.'
        }
    )

    class Meta:
        model = Product

        fields = [
            'name',
            'category',
            'description',
            'price',
            'quantity',
            'measurement_unit',
            'image',
        ]

    def clean_name(self):
        name = self.cleaned_data['name'].strip()

        if not name:
            raise forms.ValidationError(
                'Product name cannot be empty.'
            )

        return name
