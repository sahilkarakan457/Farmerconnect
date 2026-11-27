from django.db import models
from django.contrib.auth.models import User
from orders.models import Order
class Payment(models.Model):
    STATUS=[('created','Created'),('paid','Paid'),('failed','Failed'),('cod','Cash on delivery')]
    order=models.ForeignKey(Order,on_delete=models.CASCADE,related_name='payments')
    payer=models.ForeignKey(User,on_delete=models.CASCADE,related_name='payments')
    amount=models.DecimalField(max_digits=12,decimal_places=2)
    provider_order_id=models.CharField(max_length=120,blank=True)
    provider_payment_id=models.CharField(max_length=120,blank=True)
    status=models.CharField(max_length=20,choices=STATUS,default='created')
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return f'Payment #{self.pk} - {self.status}'
