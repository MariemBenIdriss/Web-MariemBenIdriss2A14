from rest_framework import generics, serializers
from rest_framework.permissions import IsAuthenticated
from .models import Medecin, Specialite

class SpecialiteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Specialite
        fields = ["id", "nom_specialite"]


class ListeSpecialites(generics.ListAPIView):
    queryset = Specialite.objects.order_by("nom_specialite")
    serializer_class = SpecialiteSerializer
    permission_classes = [IsAuthenticated]

class MedecinSerializer(serializers.ModelSerializer):
    specialites = SpecialiteSerializer(many=True, read_only=True)

    class Meta:
        model = Medecin
        fields = ["matricule_ordre", "first_name", "last_name", "specialites"]


class ListeMedecins(generics.ListAPIView):
    queryset = Medecin.objects.prefetch_related("specialites").order_by("last_name")
    serializer_class = MedecinSerializer
    permission_classes = [IsAuthenticated]