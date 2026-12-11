from datetime import date
from django.shortcuts import render, redirect, get_object_or_404
from .forms import DonorForm, RequestForm
from .models import BloodRequest, Donor, Response
from .matching import notified_donors, current_wave


def home(request):
    open_requests = BloodRequest.objects.filter(status="open").order_by("-created_at")
    return render(request, "donors/home.html", {
        "requests": open_requests,
        "donor_count": Donor.objects.count(),
        "fulfilled_count": BloodRequest.objects.filter(status="fulfilled").count(),
    })


def register_donor(request):
    form = DonorForm(request.POST or None)
    if form.is_valid():
        donor = form.save()
        return redirect("donor_page", donor_id=donor.id)
    return render(request, "donors/form.html", {"form": form, "title": "Become a donor"})


def new_request(request):
    form = RequestForm(request.POST or None)
    if form.is_valid():
        blood_request = form.save()
        return redirect("manage_request", request_id=blood_request.id, token=blood_request.token)
    return render(request, "donors/form.html", {"form": form, "title": "Request blood"})


def manage_request(request, request_id, token):
    """Private page for the requester. The token in the link is the 'password'."""
    blood_request = get_object_or_404(BloodRequest, id=request_id, token=token)
    contacted = notified_donors(blood_request)
    accepted = blood_request.responses.select_related("donor")
    return render(request, "donors/manage.html", {
        "r": blood_request,
        "wave": current_wave(blood_request),
        "contacted": contacted,
        "accepted": accepted,
    })


def fulfil_request(request, request_id, token):
    blood_request = get_object_or_404(BloodRequest, id=request_id, token=token)
    if request.method == "POST":
        blood_request.status = "fulfilled"
        blood_request.save()
        # whoever accepted is now resting, so they are not bothered again for 90 days
        for response in blood_request.responses.all():
            response.donor.last_donated = date.today()
            response.donor.save()
    return redirect("manage_request", request_id=request_id, token=token)


def donor_page(request, donor_id):
    """Shows a donor the open requests that have reached them."""
    donor = get_object_or_404(Donor, id=donor_id)
    my_requests = []
    for blood_request in BloodRequest.objects.filter(status="open"):
        contacted_ids = [d.id for d, km in notified_donors(blood_request)]
        if donor.id in contacted_ids:
            already = blood_request.responses.filter(donor=donor).exists()
            my_requests.append((blood_request, already))
    return render(request, "donors/donor_page.html", {"donor": donor, "my_requests": my_requests})


def accept_request(request, donor_id, request_id):
    if request.method == "POST":
        donor = get_object_or_404(Donor, id=donor_id)
        blood_request = get_object_or_404(BloodRequest, id=request_id, status="open")
        # only donors who have actually been contacted (their wave has opened) can accept
        contacted_ids = [d.id for d, km in notified_donors(blood_request)]
        if donor.id in contacted_ids:
            Response.objects.get_or_create(blood_request=blood_request, donor=donor)
    return redirect("donor_page", donor_id=donor_id)
