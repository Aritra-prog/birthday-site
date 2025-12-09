from django.urls import path
from . import views

app_name = 'wishes'

urlpatterns = [
    path('', views.home, name='home'),
    path('messages/', views.message_list, name='message_list'),
    path('special/', views.special_message, name='special_message'),
]
