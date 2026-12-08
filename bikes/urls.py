from django.urls import path
from django.views.generic import TemplateView

from .views import BikeCreateView, BikeDeleteView, BikeListView, BikeUpdateView


app_name = "bikes"

urlpatterns = [
    path("", TemplateView.as_view(template_name="bikes/home.html"), name="home"),
    path("bikes/", BikeListView.as_view(), name="list"),
    path("bikes/add/", BikeCreateView.as_view(), name="add"),
    path("bikes/<int:pk>/edit/", BikeUpdateView.as_view(), name="edit"),
    path("bikes/<int:pk>/delete/", BikeDeleteView.as_view(), name="delete"),
]
