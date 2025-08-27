from django.db import models

class CourseVideo(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    youtube_link = models.URLField()
    thumbnail = models.ImageField(upload_to='thumbnails/', blank=True, null=True)  # Stores actual image files



    def __str__(self):
        return self.title
