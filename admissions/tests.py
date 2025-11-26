from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Salle, Lit


class HospitalisationAPITests(APITestCase):
    def setUp(self):
        self.salle = Salle.objects.create(
            id_salle=1,
            nom_salle="Salle Test 101",
            type_salle="Chambre",
            id_service=1
        )
        self.lit = Lit.objects.create(
            id_lit=1,
            numero_lit="A101",
            id_salle=self.salle,
            disponible=True
        )

    def test_liste_lits_disponibles(self):
        url = reverse('lit-list') + 'disponibles/'
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_admission_patient(self):
        url = reverse('hospitalisation-admission')
        data = {
            'id_patient': 123,
            'id_lit': 1,
            'diagnostic': 'Test diagnostic',
            'date_entree': '2024-01-15'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        
        # Vérifier que le lit n'est plus disponible
        lit = Lit.objects.get(id_lit=1)
        self.assertFalse(lit.disponible)
