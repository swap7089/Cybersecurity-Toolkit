from django.urls import path
from . import views

urlpatterns = [
    path('', views.emergency_contacts, name='emergency_contacts'),
]
