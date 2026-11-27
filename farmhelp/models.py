from django.db import models
from django.contrib.auth.models import User
class CropConsultation(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,related_name='crop_consultations')
    crop=models.CharField(max_length=100)
    issue=models.TextField()
    location=models.CharField(max_length=150,blank=True)
    answer=models.TextField(blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return f'{self.crop} - {self.user.username}'
