from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.db import models
from django.utils import timezone


class RendezVous(models.Model):
    class Statut(models.TextChoices):
        EN_ATTENTE = "EN_ATTENTE", "En attente"
        CONFIRME = "CONFIRME", "Confirmé"
        ANNULE = "ANNULE", "Annulé"

    medecin = models.ForeignKey("Medecin.Medecin", on_delete=models.CASCADE)
    patient = models.ForeignKey("Patient.Patient", on_delete=models.CASCADE)
    motif = models.TextField()
    ordonnance = models.FileField(
        upload_to="ordonnances/",
        blank=True,
        validators=[FileExtensionValidator(["pdf"])],
    )
    statut = models.CharField(
        max_length=10,
        choices=Statut.choices,
        default=Statut.EN_ATTENTE,
    )
    duree_minutes = models.PositiveIntegerField(default=30)
    date_rdv = models.DateTimeField()
    date_creation = models.DateTimeField(auto_now_add=True)
    date_maj = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["date_rdv"]
        constraints = [
            models.UniqueConstraint(
                fields=["medecin", "date_rdv"],
                name="unique_medecin_date_rdv",
            ),
        ]

    def clean(self):
        super().clean()
        if self.date_rdv is None or self.date_rdv > timezone.now():
            return

        if not self._state.adding:
            if RendezVous.objects.filter(pk=self.pk, date_rdv=self.date_rdv).exists():
                return

        raise ValidationError({"date_rdv": "Choisissez une date et une heure futures."})