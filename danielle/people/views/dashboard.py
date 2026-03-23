from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from django.db.models import Count, Q
from datetime import datetime, timedelta

from people.models import Person
from people.models.checkin import Checkin, PatientCompanionCheckin
from people.models.home_services import HomeServices
from people.models.professional_services import ProfessionalServices


@require_http_methods(["GET"])
def dashboard(request):
    """
    Dashboard da casa de apoio com indicadores principais.
    Acessível sem autenticação.
    """
    # Data de hoje
    today = datetime.now().date()
    
    # Indicadores principais
    total_people = Person.objects.count()
    
    # Check-ins de hoje
    checkins_today = Checkin.objects.filter(
        created_at__date=today,
        active=True
    ).count()
    
    total_checkins = Checkin.objects.count()
    
    # Serviços
    total_home_services = HomeServices.objects.count()
    total_professional_services = ProfessionalServices.objects.count()
    
    # Acompanhantes
    total_companions = PatientCompanionCheckin.objects.count()
    active_companions = total_companions  # Todos os registros de acompanhantes são considerados ativos
    
    # Últimos check-ins (últimas 10)
    recent_checkins = (
        Checkin.objects
        .select_related('person')
        .order_by('-created_at')[:10]
    )
    
    # Pessoas com mais check-ins
    people_with_most_checkins = (
        Person.objects
        .annotate(checkin_count=Count('main_person'))
        .order_by('-checkin_count')[:5]
    )
    
    # Serviços de hoje
    todays_home_services = HomeServices.objects.filter(
        created_at__date=today
    ).count()
    
    todays_professional_services = ProfessionalServices.objects.filter(
        created_at__date=today
    ).count()
    
    context = {
        'total_people': total_people,
        'checkins_today': checkins_today,
        'total_checkins': total_checkins,
        'total_home_services': total_home_services,
        'total_professional_services': total_professional_services,
        'total_companions': total_companions,
        'active_companions': active_companions,
        'todays_home_services': todays_home_services,
        'todays_professional_services': todays_professional_services,
        'recent_checkins': recent_checkins,
        'people_with_most_checkins': people_with_most_checkins,
        'today': today,
    }
    
    return render(request, 'dashboard.html', context)
