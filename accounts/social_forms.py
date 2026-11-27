from allauth.account.forms import SignupForm
from django import forms
from .models import Profile

class SocialSignupForm(SignupForm):
    role = forms.ChoiceField(choices=Profile.ROLE_CHOICES, label='I am joining as')
    phone = forms.CharField(max_length=15, required=False, label='Phone number')
    location = forms.CharField(max_length=150, required=False, label='Village / city')

    def save(self, request):
        user = super().save(request)
        Profile.objects.update_or_create(
            user=user,
            defaults={
                'role': self.cleaned_data['role'],
                'phone': self.cleaned_data.get('phone', ''),
                'location': self.cleaned_data.get('location', ''),
            },
        )
        return user
