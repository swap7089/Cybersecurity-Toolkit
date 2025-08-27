from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from item.models import Item

@login_required
def index(request):
    items=Item.objects.filter(created_by=request.user)

    return render(request, 'dashboard/index.html',{
        'items': items,
    })

@login_required
def profile_view(request):
    return render(request, 'accounts/profile.html')

@login_required
def dashboard(request):
    return render(request, 'dashboard/index.html')  # Ensure 'dashboard.html' exists in templates
