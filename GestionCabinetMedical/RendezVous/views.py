from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db import IntegrityError, transaction
from django.shortcuts import redirect, render

from Patient.models import Patient
from .forms import DemandeRendezVousForm
from .models import RendezVous

@login_required(login_url="connexion_patient")
def espace_patient(request):
    patient = Patient.objects.filter(user_ptr_id=request.user.pk).first()
    if patient is None:
        raise PermissionDenied("Cette page est réservée aux comptes patients.")

    form = DemandeRendezVousForm(
        request.POST if request.method == "POST" else None,
        instance=RendezVous(patient=patient),
    )

    if request.method == "POST" and form.is_valid():
        try:
            with transaction.atomic():
                form.save()
        except IntegrityError:
            form.add_error("date_rdv", "Ce créneau n’est plus disponible.")
        else:
            return redirect("espace_patient")

    rendez_vous = (
        RendezVous.objects.filter(patient=patient)
        .select_related("medecin")
        .order_by("date_rdv")
    )

    return render(
        request,
        "RendezVous/espace_patient.html",
        {"form": form, "rendez_vous": rendez_vous},
    )