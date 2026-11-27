from django.urls import path
from .views import forecast
urlpatterns=[path('',forecast,name='weather_forecast')]
