"""
URL configuration for GestionCabinetMedical project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib.auth import views as auth_views
from RendezVous.views import espace_patient
from Medecin.api import ListeMedecins, ListeSpecialites
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path("api/specialites/", ListeSpecialites.as_view(), name="api_specialites"),
    path("api/medecins/", ListeMedecins.as_view(), name="api_medecins"),
    path("admin/", admin.site.urls),
    path("patient/", espace_patient, name="espace_patient"),
    path(
        "patient/connexion/",
        auth_views.LoginView.as_view(
            template_name="RendezVous/connexion.html",
            next_page="espace_patient",
        ),
        name="connexion_patient",
    ),
    path(
        "patient/deconnexion/",
        auth_views.LogoutView.as_view(next_page="connexion_patient"),
        name="deconnexion_patient",
    ),
]
