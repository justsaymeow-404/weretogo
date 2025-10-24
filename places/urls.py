from django.urls import path

from places.views import IndexView, place_detail

urlpatterns = [
    path('', IndexView.as_view(), name='index'),
    path('places/<int:pk>', place_detail, name="place_detail")
]
