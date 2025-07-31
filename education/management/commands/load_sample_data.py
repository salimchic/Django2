# management/commands/load_sample_data.py
from django.core.management.base import BaseCommand
from education.models import EducationalProgram
import random

class Command(BaseCommand):
    help = 'Загружает тестовые данные образовательных программ'

    def handle(self, *args, **options):
        # Удаляем существующие данные
        EducationalProgram.objects.all().delete()
        
        sample_programs = [
            {
                'name': 'Программная инженерия',
                'specialty': 'Информатика и вычислительная техника',
                'university': 'МГУ им. М.В. Ломоносова',
                'degree_level': 'bachelor',
                'duration_years': 4,
                'cost_per_year': 350000,
                'study_type': 'full_time',
                'rating': 4.8,
                'credits': 240
            },
            {
                'name': 'Искусственный интеллект',
                'specialty': 'Прикладная математика и информатика',
                'university': 'МФТИ',
                'degree_level': 'master',
                'duration_years': 2,
                'cost_per_year': 400000,
                'study_type': 'full_time',
                'rating': 4.9,
                'credits': 120
            },
            {
                'name': 'Экономика предприятий',
                'specialty': 'Экономика',
                'university': 'ВШЭ',
                'degree_level': 'bachelor',
                'duration_years': 4,
                'cost_per_year': 320000,
                'study_type': 'full_time',
                'rating': 4.5,
                'credits': 240
            },
            {
                'name': 'Клиническая психология',
                'specialty': 'Психология',
                'university': 'СПбГУ',
                'degree_level': 'specialist',
                'duration_years': 5,
                'cost_per_year': 280000,
                'study_type': 'full_time',
                'rating': 4.3,
                'credits': 300
            },
            {
                'name': 'Международные отношения',
                'specialty': 'Политология',
                'university': 'МГИМО',
                'degree_level': 'bachelor',
                'duration_years': 4,
                'cost_per_year': 450000,
                'study_type': 'full_time',
                'rating': 4.7,
                'credits': 240
            },
            {
                'name': 'Дизайн среды',
                'specialty': 'Дизайн',
                'university': 'МАРХИ',
                'degree_level': 'bachelor',
                'duration_years': 4,
                'cost_per_year': 300000,
                'study_type': 'full_time',
                'rating': 4.2,
                'credits': 240
            },
            {
                'name': 'Биотехнология',
                'specialty': 'Биология',
                'university': 'МГУ им. М.В. Ломоносова',
                'degree_level': 'master',
                'duration_years': 2,
                'cost_per_year': 380000,
                'study_type': 'full_time',
                'rating': 4.6,
                'credits': 120
            },
            {
                'name': 'Менеджмент организации',
                'specialty': 'Менеджмент',
                'university': 'РЭУ им. Г.В. Плеханова',
                'degree_level': 'bachelor',
                'duration_years': 4,
                'cost_per_year': 250000,
                'study_type': 'part_time',
                'rating': 4.0,
                'credits': 240
            },
            {
                'name': 'Право и экономика',
                'specialty': 'Юриспруденция',
                'university': 'МГЮА',
                'degree_level': 'specialist',
                'duration_years': 5,
                'cost_per_year': 330000,
                'study_type': 'evening',
                'rating': 4.4,
                'credits': 300
            },
            {
                'name': 'Архитектурное проектирование',
                'specialty': 'Архитектура',
                'university': 'МАРХИ',
                'degree_level': 'specialist',
                'duration_years': 6,
                'cost_per_year': 320000,
                'study_type': 'full_time',
                'rating': 4.5,
                'credits': 360
            }
        ]
        
        for program_data in sample_programs:
            EducationalProgram.objects.create(**program_data)
        
        self.stdout.write(
            self.style.SUCCESS(
                f'Успешно загружено {len(sample_programs)} образовательных программ'
            )
        )