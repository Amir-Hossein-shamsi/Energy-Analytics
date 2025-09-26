from django.core.management.base import BaseCommand
import pandas as pd
from devices.models import EnergyUsage
from dateutil import parser

class Command(BaseCommand):
    help = "Import energy readings from a CSV file."

    def add_arguments(self, parser):
        parser.add_argument("csvfile", type=str)

    def handle(self, *args, **options):
        csvfile = options["csvfile"]
        df = pd.read_csv(csvfile)

        count = 0
        for _, row in df.iterrows():
            timestamp = parser.parse(row["timestamp"])
            e = EnergyUsage(
                device_id=str(row["device_id"]),
                timestamp=timestamp,
                energy_kwh=float(row["energy_kwh"]),
                location=row.get("location"),
                device_type=row.get("device_type"),
            )
            e.save()
            count += 1
        self.stdout.write(self.style.SUCCESS(f"Imported {count} records"))
