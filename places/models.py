from django.contrib import admin
from django.db import models
from django.utils.html import format_html
from django_ckeditor_5.fields import CKEditor5Field


class Place(models.Model):
    title = models.CharField(max_length=128)
    short_description = CKEditor5Field(
        'Краткое описание', config_name='default')
    long_description = CKEditor5Field(
        'Полное описание', config_name='default')
    lng = models.DecimalField(max_digits=17, decimal_places=14)
    lat = models.DecimalField(max_digits=16, decimal_places=14)

    def __str__(self):
        return self.title


class PlaceImage(models.Model):
    place = models.ForeignKey(
        Place, related_name="images", on_delete=models.CASCADE)
    image = models.ImageField('Картинка', upload_to='places/')
    position = models.PositiveIntegerField(
        'Позиция', default=0, db_index=True, help_text='Порядок показа')

    class Meta:
        ordering = ('position',)

    def __str__(self):
        return f'{self.place} - {self.image.name}'

    @admin.display(description='Превью')
    def image_preview(self):
        if not self.image:
            return '-'
        return format_html('<img src="{}" style="max-height:180px; border-radius:4px;">', self.image.url)
