from django.urls import path

from apps.services import views

urlpatterns = [
    path('service/',views.service,name='service'),
]
