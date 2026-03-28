from django.urls import path

from apps.leads import views

urlpatterns = [
    path('contact-us/',views.contactFormEnquiry,name='contact'),
]
