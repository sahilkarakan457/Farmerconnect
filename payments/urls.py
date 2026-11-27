from django.urls import path
from . import views
urlpatterns=[path('<int:order_id>/choose/',views.choose_payment,name='choose_payment'),path('verify/<int:payment_id>/',views.verify_payment,name='verify_payment')]
