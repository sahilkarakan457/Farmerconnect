
from django import forms
from .models import Order


class OrderForm(forms.ModelForm):

    class Meta:
        model = Order

        fields = [
            'quantity',
            'message',
        ]

        widgets = {
            'quantity': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1,
                'step': 1,
                'placeholder': 'Enter required quantity',
                'required': True,
            }),

            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'maxlength': 2000,
                'placeholder': 'Write a message to the farmer...',
            }),
        }

        labels = {
            'quantity': 'Required Quantity',
            'message': 'Message to Farmer',
        }

    def clean_quantity(self):
        quantity = self.cleaned_data.get('quantity')

        if quantity is None or quantity <= 0:
            raise forms.ValidationError(
                'Please enter a quantity greater than zero.'
            )

        return quantity

    def clean_message(self):
        message = self.cleaned_data.get('message', '').strip()

        if len(message) > 2000:
            raise forms.ValidationError(
                'Message cannot exceed 2000 characters.'
            )

        return message
