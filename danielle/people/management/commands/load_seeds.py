"""
Django management command para carregar os seeds no banco de dados.

Uso:
  python manage.py load_seeds
"""

from django.core.management import call_command, BaseCommand
from django.core.management.base import CommandError
from pathlib import Path


class Command(BaseCommand):
    help = 'Carrega os dados de seed (fixture) no banco de dados'

    def handle(self, *args, **options):
        base_dir = Path(__file__).resolve().parent.parent.parent  # people/
        seed_dir = base_dir / 'fixtures'
        
        # Arquivos de seed na ordem de dependência
        seed_files = [
            'people.json',              # Pessoas
            'professional-services.json', # Serviços profissionais
            'home-services.json',       # Serviços domésticos
            'checkins.json',            # Check-ins
        ]
        
        self.stdout.write(self.style.SUCCESS('🌱 Iniciando carregamento de seeds...\n'))
        
        for seed_file in seed_files:
            seed_path = seed_dir / seed_file
            
            if not seed_path.exists():
                self.stdout.write(
                    self.style.WARNING(f'⚠️  Arquivo não encontrado: {seed_file}')
                )
                continue
            
            self.stdout.write(f'📥 Carregando {seed_file}...')
            
            try:
                call_command('loaddata', str(seed_path), verbosity=0)
                self.stdout.write(
                    self.style.SUCCESS(f'✅ {seed_file} carregado com sucesso!\n')
                )
            except Exception as e:
                raise CommandError(
                    self.style.ERROR(f'❌ Erro ao carregar {seed_file}: {e}')
                )
        
        # Mostrar estatísticas
        self.stdout.write('\n📊 Resumo do banco de dados:')
        self.stdout.write('=' * 50)
        
        from people.models import Person
        from people.models.checkin import Checkin, PatientCompanionCheckin
        from people.models.home_services import HomeServices
        from people.models.professional_services import ProfessionalServices
        
        people_count = Person.objects.count()
        checkin_count = Checkin.objects.count()
        companion_count = PatientCompanionCheckin.objects.count()
        home_services_count = HomeServices.objects.count()
        prof_services_count = ProfessionalServices.objects.count()
        
        self.stdout.write(f'👥 Pessoas: {people_count}')
        self.stdout.write(f'⏱️  Check-ins: {checkin_count}')
        self.stdout.write(f'🤝 Acompanhantes (Check-ins): {companion_count}')
        self.stdout.write(f'🏠 Serviços Domésticos: {home_services_count}')
        self.stdout.write(f'💼 Serviços Profissionais: {prof_services_count}')
        self.stdout.write('=' * 50)
        
        self.stdout.write(
            self.style.SUCCESS('\n🎉 Seeds carregados com sucesso!')
        )
