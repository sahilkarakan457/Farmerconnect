
from django.urls import path
from . import views

urlpatterns = [

    # Phase 5
    path(
        'request/<int:product_id>/',
        views.create_order,
        name='create_order'
    ),

    path(
        'my-orders/',
        views.my_orders,
        name='my_orders'
    ),

    # Phase 6
    path(
        'incoming/',
        views.incoming_requests,
        name='incoming_requests'
    ),

    path(
        'update/<int:order_id>/<str:new_status>/',
        views.update_order_status,
        name='update_order_status'
    ),

    # Phase 7 - Messaging
    path(
        'messages/',
        views.message_inbox,
        name='message_inbox'
    ),

    path(
        'messages/<int:order_id>/',
        views.conversation,
        name='conversation'
    ),

]
