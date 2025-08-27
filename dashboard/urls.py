from django.http import HttpResponse
from django.urls import path

from . import views

app_name='dashboard'

urlpatterns=[
   path('profile/', views.profile_view, name='profile'),
   path('', views.dashboard, name='dashboard'),
    path('',views.index, name='index'),
]