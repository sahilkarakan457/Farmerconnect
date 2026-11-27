from django.urls import path
from .views import assistant
urlpatterns=[path('',assistant,name='crop_assistant')]
