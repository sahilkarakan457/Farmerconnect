
from django.db import models
from django.contrib.auth.models import User


# ==========================================
# 1. SUPPLIER PRODUCT
# ==========================================

class SupplyProduct(models.Model):

    CATEGORY_CHOICES = [
        ('seeds', 'Seeds'),
        ('fertilizers', 'Fertilizers'),
        ('pesticides', 'Crop protection'),
        ('tools', 'Tools'),
        ('equipment', 'Equipment'),
        ('irrigation', 'Irrigation'),
        ('other', 'Other'),
    ]

    supplier = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='supply_products'
    )

    name = models.CharField(max_length=160)

    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES
    )

    description = models.TextField()

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    unit = models.CharField(
        max_length=40,
        default='piece'
    )

    stock = models.PositiveIntegerField(default=0)

    image = models.ImageField(
        upload_to='supplies/',
        blank=True,
        null=True
    )

    is_available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# ==========================================
# 2. FARMER SUPPLY REQUEST
# ==========================================

class SupplyRequest(models.Model):

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    ]

    product = models.ForeignKey(
        SupplyProduct,
        on_delete=models.PROTECT,
        related_name='supply_requests'
    )

    farmer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='supply_requests'
    )

    quantity = models.PositiveIntegerField()

    customer_name = models.CharField(max_length=150)

    phone = models.CharField(max_length=20)

    delivery_address = models.TextField()

    message = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.farmer.username} - {self.product.name} - {self.status}"
