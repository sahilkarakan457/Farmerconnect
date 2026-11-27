import os
from decimal import Decimal
from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from orders.models import Order
from .models import Payment

@login_required
@require_POST
def choose_payment(request, order_id):
    order=get_object_or_404(Order,pk=order_id,buyer=request.user)
    if order.status!='accepted':
        messages.error(request,'Payment is available after the farmer accepts the request.')
        return redirect('my_orders')
    method=request.POST.get('method','cod')
    amount=Decimal(order.product.price)*order.quantity
    if method=='cod':
        payment=Payment.objects.create(order=order,payer=request.user,amount=amount,status='cod')
        messages.success(request,'Cash on delivery selected. Pay the farmer when the order is delivered.')
        return redirect('my_orders')
    key_id=os.getenv('RAZORPAY_KEY_ID'); secret=os.getenv('RAZORPAY_KEY_SECRET')
    if not key_id or not secret:
        messages.error(request,'Online payments are not configured yet. Add Razorpay test keys in your environment, or choose cash on delivery.')
        return redirect('my_orders')
    try:
        import razorpay
        client=razorpay.Client(auth=(key_id,secret))
        rp_order=client.order.create({'amount':int(amount*100),'currency':'INR','receipt':f'fc-order-{order.pk}'})
        payment=Payment.objects.create(order=order,payer=request.user,amount=amount,provider_order_id=rp_order['id'])
        return render(request,'payments/checkout.html',{'payment':payment,'order':order,'key_id':key_id,'razorpay_order_id':rp_order['id'],'amount_paise':int(amount*100)})
    except Exception:
        messages.error(request,'Could not start Razorpay checkout. Check your test credentials and server logs.')
        return redirect('my_orders')

@login_required
@require_POST
def verify_payment(request, payment_id):
    payment=get_object_or_404(Payment,pk=payment_id,payer=request.user)
    try:
        import razorpay
        client=razorpay.Client(auth=(os.getenv('RAZORPAY_KEY_ID'),os.getenv('RAZORPAY_KEY_SECRET')))
        submitted_order_id=request.POST.get('razorpay_order_id','')
        if submitted_order_id != payment.provider_order_id:
            raise ValueError('Payment order does not match this record.')
        client.utility.verify_payment_signature({'razorpay_order_id':submitted_order_id,'razorpay_payment_id':request.POST.get('razorpay_payment_id',''),'razorpay_signature':request.POST.get('razorpay_signature','')})
        payment.provider_payment_id=request.POST.get('razorpay_payment_id',''); payment.status='paid'; payment.save(update_fields=['provider_payment_id','status'])
        messages.success(request,'Payment verified successfully.')
    except Exception:
        payment.status='failed'; payment.save(update_fields=['status'])
        messages.error(request,'Payment verification failed. Do not consider this order paid.')
    return redirect('my_orders')
