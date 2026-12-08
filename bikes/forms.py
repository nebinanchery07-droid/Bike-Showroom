from django import forms

from .models import Bike


class BikeForm(forms.ModelForm):
    class Meta:
        model = Bike
        fields = ("model_name", "brand", "colour", "price")
