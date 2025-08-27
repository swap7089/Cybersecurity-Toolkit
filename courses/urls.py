from django.urls import path
from . import views 

urlpatterns = [
    path('', views.course_videos, name='course_videos'),  
]
