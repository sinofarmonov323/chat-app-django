from django.urls import path
from .views import ChatPageView

urlpatterns = [
    path('', ChatPageView, name='chat_page'),
]