from django import forms

from ckeditor.widgets import CKEditorWidget

from places.models import Place


class PlaceForm(forms.ModelForm):
    short_description = forms.CharField(
        label='Краткое описание', widget=CKEditorWidget()
    )
    long_description = forms.CharField(
        label='Полное описание', widget=CKEditorWidget()
    )

    class Meta:
        model = Place
        fields = '__all__'
