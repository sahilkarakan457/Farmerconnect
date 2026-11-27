
from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):

    ROLE_CHOICES = [
        ('farmer', 'Farmer'),
        ('industry', 'Industry Owner'),
        ('supplier', 'Agricultural Supplier'),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES
    )

    profile_picture = models.ImageField(
        upload_to='profile_pictures/',
        blank=True,
        null=True
    )

    phone = models.CharField(max_length=15, blank=True)

    # Farmer details
    farm_name = models.CharField(max_length=150, blank=True)
    crops_grown = models.TextField(blank=True)

    # Industry details
    organization_name = models.CharField(max_length=150, blank=True)
    industry_type = models.CharField(max_length=100, blank=True)
    purchasing_requirements = models.TextField(blank=True)

    # Supplier details
    supplier_category = models.CharField(max_length=100, blank=True)
    products_supplied = models.TextField(blank=True)

    # Common details
    address = models.TextField(blank=True)
    location = models.CharField(max_length=150, blank=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.get_role_display()}"
