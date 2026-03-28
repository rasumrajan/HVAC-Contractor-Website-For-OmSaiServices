from django.urls import path

from apps.website import views

urlpatterns = [
    path('',views.home,name='home'),
    path('about/',views.about,name='about'),
    path("export-quotes/", views.export_quotes_csv, name="export_quotes"),
]
