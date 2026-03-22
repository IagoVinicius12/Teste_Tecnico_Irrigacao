from people.models import HomeServices
from people.serializers import HomeServicesSerializer
from rest_framework import filters, viewsets
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import extend_schema_view, extend_schema


@extend_schema_view(
    list=extend_schema(tags=['Home Services']),
    create=extend_schema(tags=['Home Services']),
    retrieve=extend_schema(tags=['Home Services']),
    update=extend_schema(tags=['Home Services']),
    partial_update=extend_schema(tags=['Home Services']),
    destroy=extend_schema(tags=['Home Services']),
)
class HomeServicesViewSet(viewsets.ModelViewSet):
    queryset = HomeServices.objects.all()
    serializer_class = HomeServicesSerializer
    filter_backends = [
        filters.SearchFilter, DjangoFilterBackend, filters.OrderingFilter
    ]
    search_fields = ['person__name']
    ordering_fields = ['created_at']
    permission_classes = [IsAuthenticated]