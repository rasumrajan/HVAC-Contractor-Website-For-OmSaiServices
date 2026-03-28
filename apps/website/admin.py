from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from apps.website.models import (
    AboutPageFeature,
    AboutPageIntro,
    Client,
    Enquiry,
    HeroSection,
    AboutSection,
    HVACServiceSection,
    HVACServiceItem,
    FactSection,
    FactItem,
    FeatureSection,
    FeatureItem,
    OfferingItem,
    OfferingSection,
    QuoteSection,
    ServiceItem,
    ServiceSection,
    TeamMember,
    Testimonial,
)

# ================= HEADER =================
admin.site.site_header = "Om Sai HVAC CMS"


# =================================================
# SERVICES GROUP
# =================================================
class HVACServiceItemInline(admin.TabularInline):
    model = HVACServiceItem
    extra = 1


@admin.register(HVACServiceSection)
class HVACServiceSectionAdmin(admin.ModelAdmin):
    list_display = ("id",)
    inlines = [HVACServiceItemInline]


# =================================================
# FACTS GROUP
# =================================================
class FactItemInline(admin.TabularInline):
    model = FactItem
    extra = 1
    fields = ("title", "count", "order", "is_active")


@admin.register(FactSection)
class FactSectionAdmin(admin.ModelAdmin):
    list_display = ("id", "is_active")
    inlines = [FactItemInline]


# =================================================
# FEATURES GROUP
# =================================================
class FeatureItemInline(admin.TabularInline):
    model = FeatureItem
    extra = 1
    fields = ("icon", "title", "description", "order", "is_active")


@admin.register(FeatureSection)
class FeatureSectionAdmin(admin.ModelAdmin):
    list_display = ("heading", "is_active")
    inlines = [FeatureItemInline]
    
    
#=================================================
# Service we Offering
#=================================================

# ========= INLINE ITEMS =========
class OfferingItemInline(admin.TabularInline):
    model = OfferingItem
    extra = 1
    fields = ("image", "icon", "title", "wow_delay", "order", "is_active")


# ========= SECTION ADMIN =========
@admin.register(OfferingSection)
class OfferingSectionAdmin(admin.ModelAdmin):
    list_display = ("heading", "is_active")
    inlines = [OfferingItemInline]

#========== Section end for Service Offering=======    
    
#=========Section for Quotes Contact===============

# ===== Quote Section (editable CMS) =====

@admin.register(QuoteSection)
class QuoteSectionAdmin(admin.ModelAdmin):
    list_display = ("heading", "is_active")


# ===== Quote Requests (leads) =====================

#=========Section end for Quotes Contact===========
@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "email",
        "mobile",
        "service_type",
        "created_at",
        "download_link",
    )

    def download_link(self, obj):
        url = reverse("export_quotes")
        return format_html('<a href="{}" target="_blank">Download CSV</a>', url)

    download_link.short_description = "Export"
    
# ===========Create Admin for Team Member==========

@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ["name", "designation", "is_active"]
    list_filter = ["is_active"]
    search_fields = ["name", "designation"]
    
# ============Create admin for testimonial =========

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ["name", "profession", "is_active", "order"]
    list_filter = ["is_active"]
    search_fields = ["name", "profession"]
    ordering = ["order"]
    
    
 # ===========About Us Page Intro Section Admin===
 
class AboutFeatureInline(admin.TabularInline):
    model = AboutPageFeature
    extra = 1


@admin.register(AboutPageIntro)
class AboutPageIntroAdmin(admin.ModelAdmin):
    list_display = ["heading", "years_experience", "is_active"]
    inlines = [AboutFeatureInline]    
    
#===============Admin for logo clintel============
@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ["name", "order", "is_active"]
    list_filter = ["is_active"]
    search_fields = ["name"]
    ordering = ["order"]
    
#===============Admin for Service Page first section==============
class ServiceItemInline(admin.TabularInline):
    model = ServiceItem
    extra = 1


@admin.register(ServiceSection)
class ServiceSectionAdmin(admin.ModelAdmin):
    list_display = ["title", "is_active"]
    list_filter = ["is_active"]
    inlines = [ServiceItemInline]


@admin.register(ServiceItem)
class ServiceItemAdmin(admin.ModelAdmin):
    list_display = ["title", "section", "order", "is_active"]
    list_filter = ["section", "is_active"]
    ordering = ["order"]

# =================================================
# OTHER SINGLE SECTIONS
# =================================================
admin.site.register(HeroSection)
admin.site.register(AboutSection)