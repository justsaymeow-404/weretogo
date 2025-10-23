from django.contrib import admin

from places.models import Place, PlaceImage


class PlaceImageInline(admin.TabularInline):
    model = PlaceImage
    extra = 1


@admin.register(Place)
class PlaceAdmin(admin.ModelAdmin):
    list_display = ('title', )
    fields = ('title', 'short_description', 'long_description', ('lng', 'lat'))
    inlines = [PlaceImageInline]
