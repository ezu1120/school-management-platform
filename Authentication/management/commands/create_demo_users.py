from django.core.management.base import BaseCommand
from Authentication.models import CustomUser
from Dashboard.utils import create_notification


class Command(BaseCommand):
    help = 'Create demo users for testing'

    def handle(self, *args, **options):
        # Create admin user
        if not CustomUser.objects.filter(email='admin@example.com').exists():
            admin_user = CustomUser.objects.create_user(
                username='admin@example.com',
                email='admin@example.com',
                first_name='Admin',
                last_name='User',
                password='admin123',
                is_admin=True,
                is_staff=True
            )
            create_notification(admin_user, 'Welcome to the Student Management System!')
            self.stdout.write(
                self.style.SUCCESS('Successfully created admin user: admin@example.com / admin123')
            )

        # Create teacher user
        if not CustomUser.objects.filter(email='teacher@example.com').exists():
            teacher_user = CustomUser.objects.create_user(
                username='teacher@example.com',
                email='teacher@example.com',
                first_name='Teacher',
                last_name='User',
                password='teacher123',
                is_teacher=True
            )
            create_notification(teacher_user, 'Welcome! You can now manage students.')
            self.stdout.write(
                self.style.SUCCESS('Successfully created teacher user: teacher@example.com / teacher123')
            )

        # Create student user
        if not CustomUser.objects.filter(email='student@example.com').exists():
            student_user = CustomUser.objects.create_user(
                username='student@example.com',
                email='student@example.com',
                first_name='Student',
                last_name='User',
                password='student123',
                is_student=True
            )
            create_notification(student_user, 'Welcome to your student dashboard!')
            self.stdout.write(
                self.style.SUCCESS('Successfully created student user: student@example.com / student123')
            )

        self.stdout.write(
            self.style.SUCCESS('Demo users created successfully!')
        )