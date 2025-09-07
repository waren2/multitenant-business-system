from django.urls import re_path
from . import consumers

websocket_urlpatterns = [
    re_path(r'ws/chat/(?P<business_id>\d+)/(?P<branch_id>[^/]+)/$', consumers.ChatConsumer.as_asgi()),
]
