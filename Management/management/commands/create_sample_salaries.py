from django.core.management.base import BaseCommand
from Management.models import Salary
from Teacher.models import Teacher
from Authentication.models import CustomUser
from datetime import datetime


class Command(BaseCommand):
    help = 'Create sample salary records for testing'

    def handle(self, *args, **kwargs):
        # Get all teachers
        teachers = Teacher.objects.all()
        
        if teachers.count() == 0:
            self.stdout.write(self.style.ERROR('No teachers found! Please add teachers first.'))
            return
        
        # Get an admin user for created_by
        admin_user = CustomUser.objects.filter(is_admin=True).first()
        if not admin_user:
            self.stdout.write(self.style.ERROR('No admin user found!'))
            return
        
        created_count = 0
        current_month = datetime.now().strftime('%B')
        current_year = datetime.now().year
        
        for teacher in teachers:
            # Check if salary already exists for this teacher this month
            existing = Salary.objects.filter(
                teacher=teacher,
                month=current_month,
                year=current_year
            ).exists()
            
            if not existing:
                salary = Salary.objects.create(
                    teacher=teacher,
                    month=current_month,
                    year=current_year,
                    basic_salary=5000.00,
                    allowances=500.00,
                    deductions=200.00,
                    payment_status='paid',
                    payment_date=datetime.now().date(),
                    remarks='Sample salary record',
                    created_by=admin_user
                )
                created_count += 1
                self.stdout.write(f'  ✓ Created salary for {teacher.full_name}: ${salary.net_salary}')
        
        if created_count > 0:
            self.stdout.write(self.style.SUCCESS(f'\n✅ Successfully created {created_count} salary record(s)'))
        else:
            self.stdout.write(self.style.WARNING('No new salary records created (already exist)'))
