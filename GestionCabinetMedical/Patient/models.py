from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
from django.db import models
from django.utils import timezone


def valider_date_naissance(valeur):
    if valeur >= timezone.localdate():
        raise ValidationError("La date de naissance doit être antérieure à aujourd’hui.")


class Patient(User):
    user_ptr = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        parent_link=True,
        related_name="patient_cabinet",
    )
    cin = models.CharField(
        max_length=8,
        primary_key=True,
        validators=[RegexValidator(r"^\d{8}$", "Le CIN doit contenir 8 chiffres.")],
    )
    telephone = models.CharField(
        max_length=8,
        validators=[RegexValidator(r"^\d{8}$", "Saisissez exactement 8 chiffres.")],
    )
    date_naissance = models.DateField(validators=[valider_date_naissance])