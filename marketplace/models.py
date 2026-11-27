from django.db import models
from django.contrib.auth.models import User


class Product(models.Model):

    CATEGORY_CHOICES = [
        ('vegetables', 'Vegetables'),
        ('fruits', 'Fruits'),
        ('grains', 'Grains'),
        ('pulses', 'Pulses'),
        ('other', 'Other'),
    ]

    farmer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='products'
    )

    name = models.CharField(max_length=150)

    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES
    )

    description = models.TextField()

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    UNIT_CHOICES = [
        ('kg', 'Kilogram (kg)'), ('quintal', 'Quintal (100 kg)'),
        ('tonne', 'Metric tonne (1000 kg)'), ('gram', 'Gram (g)'),
        ('litre', 'Litre (L)'), ('dozen', 'Dozen'), ('piece', 'Piece'),
        ('bag', 'Bag'), ('box', 'Box'),
    ]

    quantity = models.PositiveIntegerField()
    measurement_unit = models.CharField(max_length=20, choices=UNIT_CHOICES, default='kg')

    image = models.ImageField(
        upload_to='products/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
