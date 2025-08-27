from django.urls import path
from . import views

urlpatterns = [
    path('', views.tips_and_tricks, name='tips'),
]
