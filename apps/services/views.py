from django.shortcuts import render

from apps.services.models import ProcessMenu, ServiceLocation
from apps.website.models import ServiceSection

# Create your views here.
def service(request):
    service_section = ServiceSection.objects.filter(is_active=True).first()
    processes = ProcessMenu.objects.filter(is_active=True)
    locations = ServiceLocation.objects.filter(is_active=True)

    context = {
        "service_section":service_section,
        "processes": processes,
        "locations": locations
    }
    return render(request, "website/service.html",context)


