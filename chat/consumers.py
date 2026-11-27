import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from django.db.models import Q
from orders.models import Order, Message

class OrderChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.order_id = self.scope['url_route']['kwargs']['order_id']
        self.user = self.scope.get('user')
        if not self.user or not self.user.is_authenticated:
            await self.close(code=4401)
            return
        allowed = await self.user_can_access_order()
        if not allowed:
            await self.close(code=4403)
            return
        self.group_name = f'order_chat_{self.order_id}'
        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        if hasattr(self, 'group_name'):
            await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def receive(self, text_data=None, bytes_data=None):
        try:
            payload = json.loads(text_data or '{}')
            body = str(payload.get('message', '')).strip()[:4000]
            if not body:
                return
            saved = await self.save_message(body)
            await self.channel_layer.group_send(self.group_name, {
                'type': 'chat.message',
                'message': body,
                'sender': self.user.username,
                'sender_id': self.user.id,
                'created_at': saved,
            })
        except (ValueError, TypeError, KeyError):
            await self.send(text_data=json.dumps({'type': 'error', 'message': 'Invalid message.'}))

    async def chat_message(self, event):
        await self.send(text_data=json.dumps({
            'type': 'message', 'message': event['message'],
            'sender': event['sender'], 'sender_id': event['sender_id'],
            'created_at': event['created_at'],
        }))

    @database_sync_to_async
    def user_can_access_order(self):
        return Order.objects.filter(pk=self.order_id).filter(
            Q(buyer=self.user) | Q(farmer=self.user)
        ).exists()

    @database_sync_to_async
    def save_message(self, body):
        order = Order.objects.select_related('buyer', 'farmer').get(pk=self.order_id)
        receiver = order.farmer if order.buyer_id == self.user.id else order.buyer
        msg = Message.objects.create(order=order, sender=self.user, receiver=receiver, message=body)
        order.save(update_fields=['updated_at'])
        return msg.created_at.isoformat()
