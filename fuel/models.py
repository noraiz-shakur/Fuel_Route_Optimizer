from django.db import models


class FuelStation(models.Model):

    truckstop_name = models.CharField(max_length=255)

    address = models.CharField(max_length=500)

    city = models.CharField(max_length=100)

    state = models.CharField(max_length=100)

    retail_price = models.DecimalField(
        max_digits=6,
        decimal_places=3
    )

    latitude = models.FloatField(
        null=True,
        blank=True
    )

    longitude = models.FloatField(
        null=True,
        blank=True
    )

    def __str__(self):
        return self.truckstop_name