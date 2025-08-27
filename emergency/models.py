from django.db import models

class Helpline(models.Model):
    title = models.CharField(max_length=200)
    phone_number = models.CharField(max_length=50, blank=True, null=True)
    website = models.URLField(blank=True, null=True)
    image = models.ImageField(upload_to='helpline_images/', default='helpline_images/default.jpg')

    def __str__(self):
        return self.title
