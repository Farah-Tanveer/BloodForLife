from django.contrib import admin
from .models import Area, Hospital, Donor, BloodRequest, Response

admin.site.register(Area)
admin.site.register(Hospital)
admin.site.register(Donor)
admin.site.register(BloodRequest)
admin.site.register(Response)
