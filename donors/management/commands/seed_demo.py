from datetime import date, timedelta
from django.core.management.base import BaseCommand
from donors.models import Area, Hospital, Donor


class Command(BaseCommand):
    help = "Adds demo areas, hospitals and donors for the viva demo"

    def handle(self, *args, **options):
        # coordinates are approximate, only used for ranking by distance
        areas = {}
        for name, lat, lon in [
            ("Johar Town", 31.4697, 74.2728), ("Gulberg", 31.5204, 74.3587),
            ("Model Town", 31.4833, 74.3167), ("Township", 31.4500, 74.3000),
            ("Cantt", 31.5300, 74.4000), ("Samanabad", 31.5300, 74.2900),
        ]:
            areas[name], _ = Area.objects.get_or_create(name=name, defaults={"latitude": lat, "longitude": lon})

        for name, lat, lon in [
            ("Mayo Hospital", 31.5707, 74.3187), ("Services Hospital", 31.5380, 74.3320),
            ("Jinnah Hospital", 31.4850, 74.2970),
        ]:
            Hospital.objects.get_or_create(name=name, defaults={"latitude": lat, "longitude": lon})

        long_ago = date.today() - timedelta(days=200)
        recent = date.today() - timedelta(days=20)
        donors = [
            ("Ali Raza", "0300-1111111", "O-", "Samanabad", long_ago),
            ("Sara Khan", "0300-2222222", "O-", "Gulberg", None),
            ("Hamza Tariq", "0300-3333333", "O+", "Model Town", long_ago),
            ("Ayesha Noor", "0300-4444444", "A+", "Johar Town", None),
            ("Bilal Ahmed", "0300-5555555", "A-", "Township", long_ago),
            ("Usman Ali", "0300-6666666", "O-", "Cantt", recent),   # donated recently, will be skipped
            ("Zainab Fatima", "0300-7777777", "B+", "Gulberg", None),
            ("Omar Farooq", "0300-8888888", "AB+", "Model Town", None),
            ("Hira Malik", "0300-9999999", "O-", "Johar Town", long_ago),
        ]
        for name, phone, group, area, last in donors:
            Donor.objects.get_or_create(name=name, defaults={
                "phone": phone, "blood_group": group, "area": areas[area], "last_donated": last})
        self.stdout.write("Demo data added.")
