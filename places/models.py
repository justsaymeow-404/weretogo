from django.db import models


class Place(models.Model):
    title = models.CharField(max_length=128)
    short_description = models.TextField(null=True, blank=True)
    long_description = models.TextField(null=True, blank=True)
    image = models.ImageField(upload_to='places_images/')
