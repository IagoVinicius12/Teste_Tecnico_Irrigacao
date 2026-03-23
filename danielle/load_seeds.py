#!/usr/bin/env python
"""
Script para carregar dados de seed (fixture) no banco de dados.
Uso: python manage.py shell < load_seeds.py
Ou: python load_seeds.py (executando direto)
"""

import os
import sys
import django
from pathlib import Path

# Adicionar o diretório do projeto ao path
project_root = Path(__file__).resolve().parent
sys.path.insert(0, str(project_root))

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'danielle.settings')
django.setup()

from django.core.management import call_command
from django.db import connection

def load_seeds():
    """Carrega os arquivos de fixtures na ordem correta."""
    seed_dir = project_root / 'people' / 'fixtures'
    
    # Arquivos de seed na ordem de dependência
    seed_files = [
        'people.json',              # Pessoas (não depende de outro)
        'professional-services.json', # Serviços profissionais (depende de people)
        'home-services.json',       # Serviços domésticos (depende de people)
        'checkins.json',            # Check-ins (depende de people)
    ]
    
    print("🌱 Iniciando carregamento de seeds...\n")
    
    for seed_file in seed_files:
        seed_path = seed_dir / seed_file
        
        if not seed_path.exists():
            print(f"⚠️  Arquivo não encontrado: {seed_file}")
            continue
        
        print(f"📥 Carregando {seed_file}...")
        try:
            call_command('loaddata', str(seed_path), verbosity=1)
            print(f"✅ {seed_file} carregado com sucesso!\n")
        except Exception as e:
            print(f"❌ Erro ao carregar {seed_file}: {e}\n")
    
    # Mostrar estatísticas
    print("\n📊 Resumo do banco de dados:")
    print("=" * 50)
    
    from people.models import Person
    from people.models.checkin import Checkin, PatientCompanionCheckin
    from people.models.home_services import HomeServices
    from people.models.professional_services import ProfessionalServices
    
    print(f"👥 Pessoas: {Person.objects.count()}")
    print(f"⏱️  Check-ins: {Checkin.objects.count()}")
    print(f"🤝 Acompanhantes (Check-ins): {PatientCompanionCheckin.objects.count()}")
    print(f"🏠 Serviços Domésticos: {HomeServices.objects.count()}")
    print(f"💼 Serviços Profissionais: {ProfessionalServices.objects.count()}")
    print("=" * 50)
    print("\n🎉 Seeds carregados com sucesso!")

if __name__ == '__main__':
    load_seeds()
