import secrets
from django.db import models

BLOOD_GROUPS = [(g, g) for g in ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]]


def make_token():
    # random private code so only the requester can open the manage page
    return secrets.token_hex(4)


class Area(models.Model):
    """A neighbourhood of the city. Donors choose one of these."""
    name = models.CharField(max_length=60)
    latitude = models.FloatField()
    longitude = models.FloatField()

    def __str__(self):
        return self.name


class Hospital(models.Model):
    name = models.CharField(max_length=80)
    latitude = models.FloatField()
    longitude = models.FloatField()

    def __str__(self):
        return self.name


class Donor(models.Model):
    name = models.CharField(max_length=60)
    phone = models.CharField(max_length=20)
    blood_group = models.CharField(max_length=3, choices=BLOOD_GROUPS)
    area = models.ForeignKey(Area, on_delete=models.CASCADE)
    last_donated = models.DateField(null=True, blank=True)
    available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.blood_group})"


class BloodRequest(models.Model):
    patient_name = models.CharField(max_length=60)
    blood_group = models.CharField(max_length=3, choices=BLOOD_GROUPS)
    hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE)
    contact_phone = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, default="open")  # open or fulfilled
    token = models.CharField(max_length=10, default=make_token)

    def __str__(self):
        return f"{self.blood_group} for {self.patient_name}"


class Response(models.Model):
    """A donor saying 'yes, I can come' to a request."""
    blood_request = models.ForeignKey(BloodRequest, on_delete=models.CASCADE, related_name="responses")
    donor = models.ForeignKey(Donor, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
