from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from orders.models import Order, Message
from django.db.models import Q
@login_required
def inbox(request):
    orders=Order.objects.filter(Q(buyer=request.user)|Q(farmer=request.user)).order_by('-updated_at')
    return render(request,'chat/inbox.html',{'orders':orders})
@login_required
def room(request,order_id):
    order=get_object_or_404(Order.objects.filter(Q(buyer=request.user)|Q(farmer=request.user)),pk=order_id)
    peer=order.farmer if request.user==order.buyer else order.buyer
    messages=Message.objects.filter(order=order).select_related('sender')
    if request.method=='POST':
        body=request.POST.get('message','').strip()
        if body:
            Message.objects.create(order=order,sender=request.user,receiver=peer,message=body)
            order.save(update_fields=['updated_at'])
        return redirect('chat_room',order_id=order.pk)
    return render(request,'chat/room.html',{'order':order,'peer':peer,'conversation_messages':messages})
