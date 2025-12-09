from django.shortcuts import render
from .models import BirthdayMessage

def home(request):
    home_messages = BirthdayMessage.objects.filter(
        show_on_home=True,
        is_special=False
    ).order_by('created_at')

    # Do not fetch special for home page
    return render(request, 'wishes/home.html', {
        'home_messages': home_messages,
        'receiver_name': "My Best Friend",
    })


def message_list(request):
    messages = BirthdayMessage.objects.filter(
        show_in_list=True,
        is_special=False  # DO NOT include special letter here
    ).order_by('created_at')
    
    return render(request, 'wishes/message_list.html', {
        'messages': messages,
    })


def special_message(request):
    special = BirthdayMessage.objects.filter(is_special=True).first()

    return render(request, 'wishes/special_message.html', {
        'special': special,
        'receiver_name': special.receiver_name if special else "My Best Friend",
    })
