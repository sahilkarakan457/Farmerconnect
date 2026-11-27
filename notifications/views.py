from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from .models import Notification
@login_required
def inbox(request):
    items=Notification.objects.filter(user=request.user)
    return render(request,'notifications/inbox.html',{'items':items})
@login_required
@require_POST
def mark_read(request,pk):
    item=get_object_or_404(Notification,pk=pk,user=request.user); item.is_read=True; item.save(update_fields=['is_read'])
    return redirect(item.url or 'notification_inbox')
