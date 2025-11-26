from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db import transaction
from django.utils import timezone
from django.shortcuts import get_object_or_404
from .models import Salle, Lit, Hospitalisation
from .serializers import *


class SalleViewSet(viewsets.ModelViewSet):
    queryset = Salle.objects.all()
    serializer_class = SalleSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['id_service', 'type_salle']
    search_fields = ['nom_salle']


class LitViewSet(viewsets.ModelViewSet):
    queryset = Lit.objects.all()
    serializer_class = LitSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['disponible', 'id_salle']
    search_fields = ['numero_lit']

    @action(detail=False, methods=['get'])
    def disponibles(self, request):
        disponible = request.query_params.get('disponible', 'true').lower() == 'true'
        id_service = request.query_params.get('id_service')
        
        queryset = Lit.objects.filter(disponible=disponible)
        
        if id_service:
            queryset = queryset.filter(id_salle__id_service=id_service)
        
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def liberer(self, request, pk=None):
        lit = self.get_object()
        lit.disponible = True
        lit.save()
        
        Hospitalisation.objects.filter(
            id_lit=lit, 
            statut='En cours'
        ).update(
            statut='Clôturée',
            date_sortie=timezone.now().date()
        )
        
        return Response({'status': 'Lit libéré avec succès'})


class HospitalisationViewSet(viewsets.ModelViewSet):
    queryset = Hospitalisation.objects.all()
    serializer_class = HospitalisationSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['statut', 'id_patient']
    search_fields = ['diagnostic']

    @action(detail=False, methods=['post'])
    def admission(self, request):
        serializer = AdmissionSerializer(data=request.data)
        
        if serializer.is_valid():
            try:
                with transaction.atomic():
                    lit = Lit.objects.get(
                        id_lit=serializer.validated_data['id_lit'],
                        disponible=True
                    )
                    
                    hospitalisation = Hospitalisation.objects.create(
                        id_patient=serializer.validated_data['id_patient'],
                        id_lit=lit,
                        diagnostic=serializer.validated_data['diagnostic'],
                        date_entree=serializer.validated_data['date_entree'],
                        statut='En cours'
                    )
                    
                    lit.disponible = False
                    lit.save()
                    
                    result_serializer = HospitalisationSerializer(hospitalisation)
                    return Response(result_serializer.data, status=status.HTTP_201_CREATED)
                    
            except Lit.DoesNotExist:
                return Response(
                    {'error': 'Lit non disponible ou introuvable'}, 
                    status=status.HTTP_400_BAD_REQUEST
                )
            except Exception as e:
                return Response(
                    {'error': str(e)}, 
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['post'])
    def sortie(self, request, pk=None):
        hospitalisation = self.get_object()
        
        if hospitalisation.statut == 'Clôturée':
            return Response(
                {'error': 'Hospitalisation déjà clôturée'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        hospitalisation.date_sortie = timezone.now().date()
        hospitalisation.statut = 'Clôturée'
        hospitalisation.save()
        
        lit = hospitalisation.id_lit
        lit.disponible = True
        lit.save()
        
        serializer = self.get_serializer(hospitalisation)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def en_cours(self, request):
        queryset = Hospitalisation.objects.filter(statut='En cours')
        
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
            
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def stats(self, request):
        total_lits = Lit.objects.count()
        lits_disponibles = Lit.objects.filter(disponible=True).count()
        hospitalisations_en_cours = Hospitalisation.objects.filter(statut='En cours').count()
        hospitalisations_cloturees = Hospitalisation.objects.filter(statut='Clôturée').count()
        
        return Response({
            'total_lits': total_lits,
            'lits_disponibles': lits_disponibles,
            'lits_occupes': total_lits - lits_disponibles,
            'taux_occupation': round((1 - lits_disponibles / total_lits) * 100, 2) if total_lits > 0 else 0,
            'hospitalisations_en_cours': hospitalisations_en_cours,
            'hospitalisations_cloturees': hospitalisations_cloturees,
        })
