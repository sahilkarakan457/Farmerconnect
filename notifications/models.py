from django.db import models
from django.contrib.auth.models import User
class Notification(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,related_name='fc_notifications')
    title=models.CharField(max_length=160)
    body=models.TextField(blank=True)
    url=models.CharField(max_length=240,blank=True)
    is_read=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta: ordering=['-created_at']
    def __str__(self): return self.title
