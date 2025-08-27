from django.db import models

class Gadget(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    purchase_link = models.URLField()
    image = models.ImageField(upload_to='gadget_images/', blank=True, null=True)

    def __str__(self):
        return self.name
