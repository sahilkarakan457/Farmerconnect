
from django.urls import path
from . import views

urlpatterns = [
    path('', views.supply_list, name='supply_list'),

    path('mine/', views.my_supplies, name='my_supplies'),
    path('add/', views.add_supply, name='add_supply'),
    path('<int:pk>/edit/', views.edit_supply, name='edit_supply'),
    path('<int:pk>/delete/', views.delete_supply, name='delete_supply'),

    path('request/<int:pk>/', views.request_supply, name='request_supply'),
    path('my-requests/', views.my_supply_requests, name='my_supply_requests'),

    path('incoming-requests/', views.incoming_supply_requests, name='incoming_supply_requests'),
    path('request-status/<int:pk>/', views.update_supply_request_status, name='update_supply_request_status'),
]
