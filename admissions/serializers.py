from rest_framework import serializers
from .models import Salle, Lit, Hospitalisation


class SalleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Salle
        fields = '__all__'


class LitSerializer(serializers.ModelSerializer):
    salle_info = serializers.SerializerMethodField()

    class Meta:
        model = Lit
        fields = ['id_lit', 'numero_lit', 'id_salle', 'disponible', 'salle_info']

    def get_salle_info(self, obj):
        return {
            'nom_salle': obj.id_salle.nom_salle,
            'type_salle': obj.id_salle.type_salle
        }


class HospitalisationSerializer(serializers.ModelSerializer):
    lit_info = serializers.SerializerMethodField()
    patient_info = serializers.SerializerMethodField()

    class Meta:
        model = Hospitalisation
        fields = '__all__'

    def get_lit_info(self, obj):
        return {
            'numero_lit': obj.id_lit.numero_lit,
            'salle': obj.id_lit.id_salle.nom_salle,
            'type_salle': obj.id_lit.id_salle.type_salle
        }

    def get_patient_info(self, obj):
        return {
            'id_patient': obj.id_patient
        }


class AdmissionSerializer(serializers.Serializer):
    id_patient = serializers.IntegerField(required=True)
    id_lit = serializers.IntegerField(required=True)
    diagnostic = serializers.CharField(required=True)
    date_entree = serializers.DateField(required=True)


class SortieSerializer(serializers.Serializer):
    date_sortie = serializers.DateField(required=False)
    diagnostic_final = serializers.CharField(required=False)

