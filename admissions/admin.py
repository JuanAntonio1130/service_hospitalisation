from django.contrib import admin
from .models import Salle, Lit, Hospitalisation


@admin.register(Salle)
class SalleAdmin(admin.ModelAdmin):
    list_display = ('id_salle', 'nom_salle', 'type_salle', 'id_service')
    list_filter = ('type_salle', 'id_service')
    search_fields = ('nom_salle',)
    ordering = ('id_salle',)


@admin.register(Lit)
class LitAdmin(admin.ModelAdmin):
    list_display = ('id_lit', 'numero_lit', 'id_salle', 'disponible')
    list_filter = ('disponible', 'id_salle__type_salle')
    search_fields = ('numero_lit', 'id_salle__nom_salle')
    ordering = ('id_salle', 'numero_lit')


@admin.register(Hospitalisation)
class HospitalisationAdmin(admin.ModelAdmin):
    list_display = ('id_hosp', 'id_patient', 'id_lit', 'date_entree', 'date_sortie', 'statut')
    list_filter = ('statut', 'date_entree')
    search_fields = ('id_patient', 'diagnostic')
    readonly_fields = ('date_entree',)
    ordering = ('-date_entree',)
