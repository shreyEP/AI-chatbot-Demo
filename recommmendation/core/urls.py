# core/urls.py
from django.urls import path
from .views import recommend_services, interact_with_service,chat_view,chat_api

urlpatterns = [
    path('recommend/', recommend_services, name='recommend'),
    path('interact/<int:service_id>/<str:action>/', interact_with_service, name='interact'),
    # --- Add the new chatbot URLs ---
    path('chat/', chat_view, name='chat_view'),
    path('api/chat/', chat_api, name='chat_api'),
]
