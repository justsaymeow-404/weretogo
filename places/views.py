from django.urls import reverse
from django.shortcuts import render
from django.views.generic import TemplateView

from places.models import Place

from typing import Any, Dict, Iterable


class IndexView(TemplateView):
    """
    View main page.
    """
    
    template_name = 'places/index.html'
    features = []

    def get_queryset(self):
        return (Place.objects.all().only('title', 'lat', 'lng')) 

    def to_feature(self, place: Place) -> Dict[str, Any]:
        feature = {
            "type": "Feature",
            "geometry": {
                "type": "Point",
                "coordinates": [float(place.lng), float(place.lat)]
            },
            "properties": {
                "title": place.title,
                "placeId": place.pk,
            }
        }
        return feature

    def build_feature_collection(self, places: Iterable[Place]) -> Dict[str, Any]:
        return {
            "type": "FeatureCollection",
            "features": [self.to_feature(p) for p in places]
        }

    def get_context_data(self, **kwargs):
        context = super(IndexView, self).get_context_data(**kwargs)
        context['title'] = 'Куда пойти — Москва глазами Артёма'
        context["places_geojson"] = self.build_feature_collection(self.get_queryset())
        return context

