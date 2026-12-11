"""The heart of the project: who should be contacted for a blood request?"""
from datetime import date, timedelta
from django.utils import timezone
from .models import Donor

# Key = patient's blood group. Value = donor groups that can safely give to them.
CAN_RECEIVE_FROM = {
    "A+":  ["A+", "A-", "O+", "O-"],
    "A-":  ["A-", "O-"],
    "B+":  ["B+", "B-", "O+", "O-"],
    "B-":  ["B-", "O-"],
    "AB+": ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"],
    "AB-": ["A-", "B-", "AB-", "O-"],
    "O+":  ["O+", "O-"],
    "O-":  ["O-"],
}

GAP_DAYS = 90        # a donor must wait this long between donations
WAVE_SIZE = 3        # how many donors are contacted in each wave
WAVE_MINUTES = 10    # a new wave opens after this many minutes


def distance_km(lat1, lon1, lat2, lon2):
    """Rough straight line distance. Good enough for one city."""
    up_down = (lat1 - lat2) * 111
    left_right = (lon1 - lon2) * 111 * 0.85
    return (up_down ** 2 + left_right ** 2) ** 0.5


def find_donors(blood_request):
    """Step 1 to 3: compatible group, eligible by date, sorted by distance."""
    safe_groups = CAN_RECEIVE_FROM[blood_request.blood_group]
    cutoff = date.today() - timedelta(days=GAP_DAYS)
    hospital = blood_request.hospital

    result = []
    for donor in Donor.objects.filter(blood_group__in=safe_groups, available=True):
        if donor.last_donated and donor.last_donated > cutoff:
            continue  # donated too recently
        km = distance_km(donor.area.latitude, donor.area.longitude,
                         hospital.latitude, hospital.longitude)
        result.append((donor, round(km, 1)))

    result.sort(key=lambda pair: pair[1])  # nearest first
    return result


def current_wave(blood_request):
    """Step 4: wave 1 starts at once, then one more wave every WAVE_MINUTES."""
    minutes = (timezone.now() - blood_request.created_at).total_seconds() / 60
    return 1 + int(minutes // WAVE_MINUTES)


def notified_donors(blood_request):
    """Donors who have been contacted so far (grows wave by wave)."""
    everyone = find_donors(blood_request)
    return everyone[: current_wave(blood_request) * WAVE_SIZE]
