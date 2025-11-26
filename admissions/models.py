from django.db import models


class Salle(models.Model):
    id_salle = models.AutoField(primary_key=True)
    nom_salle = models.CharField(max_length=100, blank=True, null=True)
    type_salle = models.CharField(max_length=50, blank=True, null=True)
    id_service = models.IntegerField(blank=True, null=True)

    class Meta:
        db_table = 'salles'

    def __str__(self):
        return f"{self.nom_salle} ({self.type_salle})"


class Lit(models.Model):
    id_lit = models.AutoField(primary_key=True)
    numero_lit = models.CharField(max_length=10, blank=True, null=True)
    id_salle = models.ForeignKey(
        Salle,
        on_delete=models.CASCADE,
        db_column='id_salle',
        null=True,
        blank=True,
    )
    disponible = models.BooleanField(default=True)

    class Meta:
        db_table = 'lits'

    def __str__(self):
        return f"Lit {self.numero_lit} - {'Disponible' if self.disponible else 'Occupé'}"


class Hospitalisation(models.Model):
    STATUT_CHOICES = [
        ('En cours', 'En cours'),
        ('Clôturée', 'Clôturée'),
    ]

    id_hosp = models.AutoField(primary_key=True)
    id_patient = models.IntegerField(blank=True, null=True)
    id_lit = models.ForeignKey(
        Lit,
        on_delete=models.CASCADE,
        db_column='id_lit',
        null=True,
        blank=True,
    )
    date_entree = models.DateField(blank=True, null=True)
    date_sortie = models.DateField(blank=True, null=True)
    diagnostic = models.TextField(blank=True, null=True)
    statut = models.CharField(max_length=10, choices=STATUT_CHOICES, default='En cours')

    class Meta:
        db_table = 'hospitalisations'

    def __str__(self):
        return f"Hospitalisation {self.id_hosp} - Patient {self.id_patient}"
