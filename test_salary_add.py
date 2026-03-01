import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'main.settings')
django.setup()

from Management.models import Salary
from Teacher.models import Teacher
from Authentication.models import CustomUser
from datetime import datetime

print("Testing Salary Add Functionality...")
print("-" * 70)

# Check teachers
teachers = Teacher.objects.all()
print(f"✓ Teachers available: {teachers.count()}")

if teachers.count() == 0:
    print("❌ No teachers found! Cannot test salary add.")
    exit()

# Get first teacher
teacher = teachers.first()
print(f"  Using teacher: {teacher.full_name} (ID: {teacher.id})")

# Get admin user
admin = CustomUser.objects.filter(is_admin=True).first()
if not admin:
    print("❌ No admin user found!")
    exit()

print(f"✓ Admin user: {admin.username}")

# Try to create a salary
try:
    # Check if salary already exists
    existing = Salary.objects.filter(
        teacher=teacher,
        month='March',
        year=2026
    ).first()
    
    if existing:
        print(f"\n⚠ Salary already exists for {teacher.full_name} - March 2026")
        print(f"  Slug: {existing.slug}")
        print(f"  Net Salary: ${existing.net_salary}")
    else:
        salary = Salary.objects.create(
            teacher=teacher,
            month='March',
            year=2026,
            basic_salary=6000.00,
            allowances=600.00,
            deductions=300.00,
            payment_status='pending',
            remarks='Test salary',
            created_by=admin
        )
        print(f"\n✅ Successfully created salary!")
        print(f"  Teacher: {salary.teacher.full_name}")
        print(f"  Month/Year: {salary.month} {salary.year}")
        print(f"  Basic: ${salary.basic_salary}")
        print(f"  Allowances: ${salary.allowances}")
        print(f"  Deductions: ${salary.deductions}")
        print(f"  Net Salary: ${salary.net_salary}")
        print(f"  Slug: {salary.slug}")
        print(f"  Status: {salary.payment_status}")
        
except Exception as e:
    print(f"\n❌ Error creating salary: {str(e)}")
    import traceback
    traceback.print_exc()

print("-" * 70)
