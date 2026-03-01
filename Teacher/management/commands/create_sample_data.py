from django.core.management.base import BaseCommand
from Teacher.models import Department, Subject, Teacher
from Authentication.models import CustomUser
from datetime import date


class Command(BaseCommand):
    help = 'Create sample departments, subjects, and teachers'

    def handle(self, *args, **options):
        # Create departments
        departments_data = [
            {'name': 'Computer Science', 'description': 'Department of Computer Science and Engineering'},
            {'name': 'Mathematics', 'description': 'Department of Mathematics and Statistics'},
            {'name': 'Physics', 'description': 'Department of Physics and Applied Sciences'},
            {'name': 'English', 'description': 'Department of English Literature and Language'},
        ]

        departments = {}
        for dept_data in departments_data:
            dept, created = Department.objects.get_or_create(
                name=dept_data['name'],
                defaults={'description': dept_data['description']}
            )
            departments[dept_data['name']] = dept
            if created:
                self.stdout.write(f"Created department: {dept.name}")

        # Create subjects
        subjects_data = [
            {'name': 'Data Structures', 'code': 'CS101', 'department': 'Computer Science', 'credits': 4},
            {'name': 'Algorithms', 'code': 'CS102', 'department': 'Computer Science', 'credits': 4},
            {'name': 'Database Systems', 'code': 'CS201', 'department': 'Computer Science', 'credits': 3},
            {'name': 'Calculus I', 'code': 'MATH101', 'department': 'Mathematics', 'credits': 4},
            {'name': 'Linear Algebra', 'code': 'MATH201', 'department': 'Mathematics', 'credits': 3},
            {'name': 'Physics I', 'code': 'PHY101', 'department': 'Physics', 'credits': 4},
            {'name': 'English Literature', 'code': 'ENG101', 'department': 'English', 'credits': 3},
        ]

        for subj_data in subjects_data:
            subject, created = Subject.objects.get_or_create(
                code=subj_data['code'],
                defaults={
                    'name': subj_data['name'],
                    'department': departments[subj_data['department']],
                    'credits': subj_data['credits']
                }
            )
            if created:
                self.stdout.write(f"Created subject: {subject.name} ({subject.code})")

        self.stdout.write(
            self.style.SUCCESS('Sample data created successfully!')
        )