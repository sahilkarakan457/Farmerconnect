
from django.db.models import Q
from django.db import transaction
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from marketplace.models import Product
from .models import Order, Message
from .forms import OrderForm
from notifications.models import Notification


# =========================================
# CREATE PURCHASE REQUEST (INDUSTRY OWNER)
# =========================================

@login_required
def create_order(request, product_id):

    product = get_object_or_404(
        Product,
        id=product_id
    )

    if request.user.profile.role != 'industry':
        messages.error(
            request,
            'Only industry owners can send purchase requests.'
        )
        return redirect('product_list')

    if product.farmer == request.user:
        messages.error(
            request,
            'You cannot request your own product.'
        )
        return redirect('product_list')

    if request.method == 'POST':

        form = OrderForm(request.POST)

        if form.is_valid():

            quantity = form.cleaned_data['quantity']

            if quantity > product.quantity:

                form.add_error(
                    'quantity',
                    'Requested quantity exceeds available stock.'
                )

            else:

                order = form.save(commit=False)

                order.buyer = request.user
                order.farmer = product.farmer
                order.product = product

                order.save()
                Notification.objects.create(user=product.farmer, title='New purchase request', body=f'{request.user.username} requested {quantity} unit(s) of {product.name}.', url='/orders/incoming/')

                messages.success(
                    request,
                    'Purchase request sent successfully!'
                )

                return redirect('my_orders')

    else:
        form = OrderForm()

    return render(
        request,
        'orders/create_order.html',
        {
            'form': form,
            'product': product
        }
    )


# =========================================
# INDUSTRY OWNER - MY PURCHASE REQUESTS
# =========================================

@login_required
def my_orders(request):

    orders = Order.objects.filter(
        buyer=request.user
    ).order_by('-created_at')

    return render(
        request,
        'orders/my_orders.html',
        {'orders': orders}
    )


# =========================================
# FARMER - INCOMING PURCHASE REQUESTS
# =========================================

@login_required
def incoming_requests(request):

    if request.user.profile.role != 'farmer':

        messages.error(
            request,
            'Only farmers can view incoming requests.'
        )

        return redirect('product_list')

    orders = Order.objects.filter(
        farmer=request.user
    ).order_by('-created_at')

    return render(
        request,
        'orders/farmer_requests.html',
        {'orders': orders}
    )


# =========================================
# FARMER - ACCEPT OR REJECT REQUEST
# =========================================

@login_required
def update_order_status(request, order_id, new_status):

    if request.method != 'POST':
        return redirect('incoming_requests')

    if request.user.profile.role != 'farmer':

        messages.error(
            request,
            'Access denied.'
        )

        return redirect('product_list')

    if new_status not in ['accepted', 'rejected']:

        messages.error(
            request,
            'Invalid order status.'
        )

        return redirect('incoming_requests')

    with transaction.atomic():

        order = get_object_or_404(
            Order.objects.select_for_update(),
            id=order_id,
            farmer=request.user
        )

        if order.status != 'pending':

            messages.error(
                request,
                'This request has already been processed.'
            )

            return redirect('incoming_requests')

        if new_status == 'accepted':

            product = Product.objects.select_for_update().get(
                id=order.product_id
            )

            if order.quantity > product.quantity:

                messages.error(
                    request,
                    'Not enough stock is available to accept this request.'
                )

                return redirect('incoming_requests')

            product.quantity -= order.quantity

            product.save(
                update_fields=['quantity']
            )

        order.status = new_status

        order.save(
            update_fields=['status', 'updated_at']
        )
        Notification.objects.create(user=order.buyer, title=f'Order {new_status}', body=f'Your request for {order.product.name} was {new_status}.', url='/orders/my-orders/')

    messages.success(
        request,
        f'Purchase request {new_status} successfully.'
    )

    return redirect('incoming_requests')


# =========================================
# MESSAGE INBOX
# =========================================

@login_required
def message_inbox(request):

    orders = Order.objects.filter(
        Q(buyer=request.user) |
        Q(farmer=request.user)
    ).filter(
        messages__isnull=False
    ).distinct().order_by('-updated_at')

    return render(
        request,
        'orders/message_inbox.html',
        {'orders': orders}
    )


# =========================================
# CONVERSATION BETWEEN FARMER AND BUYER
# =========================================

@login_required
def conversation(request, order_id):

    order = get_object_or_404(
        Order.objects.filter(
            Q(buyer=request.user) |
            Q(farmer=request.user)
        ),
        id=order_id
    )

    if request.user == order.buyer:
        receiver = order.farmer
    else:
        receiver = order.buyer

    if request.method == 'POST':

        message_text = request.POST.get(
            'message',
            ''
        ).strip()

        if message_text:

            Message.objects.create(
                order=order,
                sender=request.user,
                receiver=receiver,
                message=message_text
            )

            return redirect(
                'conversation',
                order_id=order.id
            )

    messages_list = Message.objects.filter(
        order=order
    ).select_related(
        'sender',
        'receiver'
    )

    return render(
        request,
        'orders/conversation.html',
        {
            'order': order,
            'messages': messages_list,
            'receiver': receiver
        }
    )
