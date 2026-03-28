from django.shortcuts import redirect, render
from django.core.mail import send_mail
from apps.leads.models import ContactQuery
from apps.website.models import ServiceSection

# Create your views here.
def service(request):
    service_section = ServiceSection.objects.filter(is_active=True).first()
    context = {
        "service_section":service_section,
    }
    return render(request, "website/service.html",context)

def contactFormEnquiry(request):

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        # Save in database
        ContactQuery.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        # Send email notification
        send_mail(
            subject,
            message,
            email,
            ["yourgmail@gmail.com"],
            fail_silently=False
        )

        return redirect("contact")

    return render(request, "website/contact-us.html")