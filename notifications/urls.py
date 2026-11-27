from django.urls import path
from . import views
urlpatterns=[path('',views.inbox,name='notification_inbox'),path('<int:pk>/read/',views.mark_read,name='notification_read')]
