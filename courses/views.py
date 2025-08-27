from django.shortcuts import render
from .models import CourseVideo

def course_videos(request):
    videos = CourseVideo.objects.all()
    return render(request, 'courses/course_videos.html', {'videos': videos})