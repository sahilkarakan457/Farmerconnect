
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from .models import Profile


class RegistrationForm(forms.ModelForm):

    username = forms.CharField(max_length=150)
    email = forms.EmailField()
    password = forms.CharField(
        validators=[validate_password],
        widget=forms.PasswordInput
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput
    )

    class Meta:
        model = Profile
        fields = [
            'role',
            'profile_picture',
            'phone',
            'farm_name',
            'crops_grown',
            'organization_name',
            'industry_type',
            'purchasing_requirements',
            'supplier_category',
            'products_supplied',
            'address',
            'location',
            'description',
        ]

    def clean_username(self):
        username = self.cleaned_data['username'].strip()

        if User.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError("Username already exists.")

        return username

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Email already registered.")

        return email

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')
        role = cleaned_data.get('role')

        if password and confirm_password and password != confirm_password:
            self.add_error('confirm_password', "Passwords do not match.")

        if role == 'farmer':
            if not cleaned_data.get('farm_name'):
                self.add_error('farm_name', "Farm name is required.")

            if not cleaned_data.get('crops_grown'):
                self.add_error('crops_grown', "Enter your crops.")

        elif role == 'industry':
            if not cleaned_data.get('organization_name'):
                self.add_error('organization_name', "Company name is required.")

            if not cleaned_data.get('industry_type'):
                self.add_error('industry_type', "Industry type is required.")

        elif role == 'supplier':
            if not cleaned_data.get('organization_name'):
                self.add_error('organization_name', "Business name is required.")

            if not cleaned_data.get('supplier_category'):
                self.add_error('supplier_category', "Supplier category is required.")

            if not cleaned_data.get('products_supplied'):
                self.add_error('products_supplied', "Enter products supplied.")

        return cleaned_data

    def save(self, commit=True):
        profile = super().save(commit=False)

        user = User.objects.create_user(
            username=self.cleaned_data['username'],
            email=self.cleaned_data['email'],
            password=self.cleaned_data['password']
        )

        profile.user = user

        if commit:
            profile.save()

        return profile


class ProfileUpdateForm(forms.ModelForm):

    first_name = forms.CharField(
        max_length=150,
        required=False,
        label="Full name"
    )

    last_name = forms.CharField(
        max_length=150,
        required=False
    )

    email = forms.EmailField()

    class Meta:
        model = Profile
        fields = [
            'profile_picture',
            'phone',
            'farm_name',
            'crops_grown',
            'organization_name',
            'industry_type',
            'purchasing_requirements',
            'supplier_category',
            'products_supplied',
            'location',
            'address',
            'description',
        ]

        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'address': forms.Textarea(attrs={'rows': 3}),
            'crops_grown': forms.Textarea(attrs={'rows': 3}),
            'products_supplied': forms.Textarea(attrs={'rows': 3}),
            'purchasing_requirements': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if self.instance and self.instance.user_id:
            self.fields['first_name'].initial = self.instance.user.first_name
            self.fields['last_name'].initial = self.instance.user.last_name
            self.fields['email'].initial = self.instance.user.email

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()

        if User.objects.filter(email__iexact=email).exclude(
            pk=self.instance.user_id
        ).exists():
            raise forms.ValidationError("This email is already in use.")

        return email

    def save(self, commit=True):
        profile = super().save(commit=False)

        user = profile.user
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.email = self.cleaned_data['email']

        if commit:
            user.save()
            profile.save()

        return profile
