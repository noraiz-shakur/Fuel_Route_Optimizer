import pandas as pd

from django.core.management.base import (
    BaseCommand
)

from fuel.models import (
    FuelStation
)


class Command(BaseCommand):

    def handle(self, *args, **kwargs):

        df = pd.read_csv(
            "data/fuel-prices.csv"
        )

        for _, row in df.iterrows():

            FuelStation.objects.create(
                truckstop_name=row[
                    "Truckstop Name"
                ],
                address=row[
                    "Address"
                ],
                city=row[
                    "City"
                ],
                state=row[
                    "State"
                ],
                retail_price=row[
                    "Retail Price"
                ]
            )

        self.stdout.write(
            self.style.SUCCESS(
                "Imported Successfully"
            )
        )