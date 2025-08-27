from django.db import models

class Tip(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='tips_images/', default='tips_images/default_image.jpg')

    def __str__(self):
        return self.title
