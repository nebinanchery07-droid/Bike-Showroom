from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import BikeForm
from .models import Bike


class BikeListView(ListView):
    model = Bike
    context_object_name = "bikes"
    ordering = "pk"


class BikeCreateView(SuccessMessageMixin, CreateView):
    model = Bike
    form_class = BikeForm
    success_url = reverse_lazy("bikes:list")
    success_message = "Bike added to the inventory."
    extra_context = {"page_title": "Add Bike", "submit_label": "Add Bike"}


class BikeUpdateView(SuccessMessageMixin, UpdateView):
    model = Bike
    form_class = BikeForm
    success_url = reverse_lazy("bikes:list")
    success_message = "Bike details updated."
    extra_context = {"page_title": "Edit Bike", "submit_label": "Save Changes"}


class BikeDeleteView(SuccessMessageMixin, DeleteView):
    model = Bike
    success_url = reverse_lazy("bikes:list")
    success_message = "Bike removed from the inventory."
