from django.contrib import admin

from adminsortable2.admin import SortableInlineAdminMixin, SortableAdminBase

from places.models import Place, PlaceImage


class PlaceImageInline(SortableInlineAdminMixin, admin.StackedInline):
    model = PlaceImage
    sortable = 'position'
    fields = ('image', 'image_preview', 'position')
    readonly_fields = ('image_preview', )
    extra = 0


@admin.register(Place)
class PlaceAdmin(SortableAdminBase, admin.ModelAdmin):
    list_display = ('title', )
    fields = ('title', 'short_description', 'long_description', ('lng', 'lat'))
    inlines = [PlaceImageInline]
