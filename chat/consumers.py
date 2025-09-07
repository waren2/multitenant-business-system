import json
from channels.generic.websocket import AsyncWebsocketConsumer
from .models import ChatMessage
from django.contrib.auth import get_user_model
from asgiref.sync import sync_to_async
from django.core.mail import send_mail
from django.conf import settings

User = get_user_model()

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        # URL route: /ws/chat/<business_id>/<branch_id>/
        self.business_id = self.scope['url_route']['kwargs']['business_id']
        self.branch_id = self.scope['url_route']['kwargs'].get('branch_id', 'all')
        self.room_group_name = f"chat_{self.business_id}_{self.branch_id}"
        await self.channel_layer.group_add(self.room_group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.room_group_name, self.channel_name)

    async def receive(self, text_data):
        data = json.loads(text_data)
        sender_name = data.get('sender_name')
        role = data.get('role')
        message = data.get('message')
        # persist
        await sync_to_async(ChatMessage.objects.create)(
            business_id=self.business_id,
            branch_id=(None if self.branch_id == 'all' else self.branch_id),
            sender_name=sender_name,
            sender_role=role,
            message=message
        )
        # send email notifications (sync)
        await sync_to_async(self._send_notifications)(sender_name, role, message)
        # broadcast
        await self.channel_layer.group_send(self.room_group_name, {"type": "chat_message", "message": message, "sender_name": sender_name, "role": role})

    async def chat_message(self, event):
        await self.send(text_data=json.dumps({"sender_name": event['sender_name'], "role": event['role'], "message": event['message']}))

    def _send_notifications(self, sender_name, role, message):
        try:
            # send to all business users with email
            recipients = [u.email for u in User.objects.filter(business_id=self.business_id) if u.email]
            subject = f"New chat message from {sender_name} ({role})"
            body = f"Sender: {sender_name}\nRole: {role}\nMessage:\n{message}"
            if recipients:
                send_mail(subject, body, settings.DEFAULT_FROM_EMAIL, recipients, fail_silently=True)
        except Exception:
            pass
