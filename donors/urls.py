from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("donate/", views.register_donor, name="register_donor"),
    path("request/new/", views.new_request, name="new_request"),
    path("request/<int:request_id>/<str:token>/", views.manage_request, name="manage_request"),
    path("request/<int:request_id>/<str:token>/fulfil/", views.fulfil_request, name="fulfil_request"),
    path("donor/<int:donor_id>/", views.donor_page, name="donor_page"),
    path("donor/<int:donor_id>/accept/<int:request_id>/", views.accept_request, name="accept_request"),
]
