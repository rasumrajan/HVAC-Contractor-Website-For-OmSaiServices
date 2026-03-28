import csv
import re
from django.http import HttpResponse
from django.core.mail import send_mail
from django.contrib import messages
from django.shortcuts import redirect, render

from apps.website.models import (
    AboutPageIntro,
    AboutSection,
    Client,
    Enquiry,
    FactSection,
    FeatureSection,
    HVACServiceSection,
    HeroSection,
    OfferingSection,
    QuoteSection,
    ServiceSection,
    TeamMember,
    Testimonial,
)


# ================= HOME =================
def home(request):

    heroSectionView = HeroSection.objects.all().order_by("updated_at")
    service_section = HVACServiceSection.objects.prefetch_related("items").first()
    about = AboutSection.objects.first()
    fact_section = FactSection.objects.filter(is_active=True).first()
    feature_section = FeatureSection.objects.filter(is_active=True).first()
    offering_section = OfferingSection.objects.filter(is_active=True).first()
    quote_section = QuoteSection.objects.filter(is_active=True).first()
    team = TeamMember.objects.filter(is_active=True).order_by("-created_at")
    testimonials = Testimonial.objects.filter(is_active=True)
    
    # ===== Handle Quote Form =====
    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        mobile = request.POST.get("mobile")
        service_type = request.POST.get("service_type")
        message = request.POST.get("message")

        # Mobile validation (10 digits)
        if not re.match(r'^[6-9]\d{9}$', mobile):
            messages.error(request, "Please enter a valid 10 digit mobile number.")
            return redirect("home")

        Enquiry.objects.create(
            name=name,
            email=email,
            mobile=mobile,
            service_type=service_type,
            message=message
        )
        # send email notification
        send_mail(
            "New HVAC Lead",
            f"""
            New enquiry received:

            Name: {name}
            Email: {email}
            Mobile: {mobile}
            Service: {service_type}

            Message:
            {message}
            """,
            "noreply@yourdomain.com",
            ["enquiry@omsaips.com"],
        )

        messages.success(request, "Thank you! Our team will contact you soon.")
        return redirect("home")

    

    context = {
        "heroSectionView": heroSectionView,
        "service_section": service_section,
        "about": about,
        "section": fact_section,
        "feature_section": feature_section,
        "offering_section": offering_section,
        "quote_section": quote_section,
        "team": team,
        "testimonials": testimonials,
        
    }

    return render(request, "website/index.html", context)


# ================= OTHER PAGES =================
def about(request):
    about = AboutPageIntro.objects.filter(is_active=True).first()
    clients = Client.objects.filter(is_active=True)
    context = {
        "about":about,
        "clients":clients,
    }
    return render(request, "website/about_us.html",context)







# ================= EXPORT CSV =================
def export_quotes_csv(request):

    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="quotes.csv"'

    writer = csv.writer(response)
    writer.writerow(["Name", "Email", "Mobile", "Service", "Message", "Date"])

    for q in Enquiry.objects.all():
        writer.writerow([
            q.name,
            q.email,
            q.mobile,
            q.service_type,
            q.message,
            q.created_at,
        ])

    return response

#========================================================
# About Us Page Intro Section 
#========================================================

