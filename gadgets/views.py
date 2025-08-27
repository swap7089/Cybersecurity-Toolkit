from django.shortcuts import render
from .models import Gadget

def gadget_list(request):
    gadgets = Gadget.objects.all()
    return render(request, 'gadgets/gadget_list.html', {'gadgets': gadgets})
