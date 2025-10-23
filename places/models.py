from django.db import models


class Place(models.Model):
    title = models.CharField(max_length=128)
    short_description = models.TextField(null=True, blank=True)
    long_description = models.TextField(null=True, blank=True)
    lng = models.DecimalField(max_digits=18, decimal_places=15)
    lat = models.DecimalField(max_digits=17, decimal_places=15)


class PlaceImage(models.Model):
    place = models.ForeignKey(Place, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='place_images/')
