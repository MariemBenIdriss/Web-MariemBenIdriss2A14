from django import forms

from .models import RendezVous


class DemandeRendezVousForm(forms.ModelForm):
    class Meta:
        model = RendezVous
        fields = ["medecin", "date_rdv", "motif"]
        labels = {
            "medecin": "Médecin",
            "date_rdv": "Date et heure du rendez-vous",
            "motif": "Motif de la consultation",
        }
        widgets = {
            "date_rdv": forms.DateTimeInput(
                format="%Y-%m-%dT%H:%M",
                attrs={"type": "datetime-local"},
            ),
            "motif": forms.Textarea(attrs={"rows": 3}),
        }