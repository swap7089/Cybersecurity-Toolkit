from django.shortcuts import render
from .models import Helpline

def emergency_contacts(request):
    contacts = Helpline.objects.all()
    return render(request, 'emergency/contacts.html', {'contacts': contacts})
