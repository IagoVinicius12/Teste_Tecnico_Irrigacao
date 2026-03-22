from people.models import Person
from people.serializers import PersonSerializer
from rest_framework import viewsets, filters
from rest_framework.permissions import IsAuthenticated
from drf_spectacular.utils import extend_schema_view, extend_schema


@extend_schema_view(
    list=extend_schema(tags=['People']),
    create=extend_schema(tags=['People']),
    retrieve=extend_schema(tags=['People']),
    update=extend_schema(tags=['People']),
    partial_update=extend_schema(tags=['People']),
    destroy=extend_schema(tags=['People']),
)
class PersonViewSet(viewsets.ModelViewSet):
    queryset = Person.objects.all()
    serializer_class = PersonSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name']
    ordering_fields = ['name']
    permission_classes = [IsAuthenticated]
