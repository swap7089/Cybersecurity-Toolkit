from django.shortcuts import render
from .models import Tip

def tips_and_tricks(request):
    tips = Tip.objects.all()  # Fetch all tips
    return render(request, 'tips/tips.html', {'tips': tips})

