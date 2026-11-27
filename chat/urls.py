from django.urls import path
from . import views
urlpatterns=[path('',views.inbox,name='chat_inbox'),path('<int:order_id>/',views.room,name='chat_room')]
