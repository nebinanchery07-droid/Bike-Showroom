from django.db import models


class Bike(models.Model):
    model_name = models.CharField(max_length=100)
    brand = models.CharField(max_length=100)
    colour = models.CharField(max_length=60)
    price = models.CharField(max_length=40)

    def __str__(self):
        return self.model_name
