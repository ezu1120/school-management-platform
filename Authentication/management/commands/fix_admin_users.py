from django.core.management.base import BaseCommand
from Authentication.models import CustomUser


class Command(BaseCommand):
    help = 'Fix admin users by setting is_staff=True for all users with is_admin=True'

    def handle(self, *args, **kwargs):
        # Find all admin users without is_staff
        admin_users = CustomUser.objects.filter(is_admin=True, is_staff=False)
        count = admin_users.count()
        
        if count == 0:
            self.stdout.write(self.style.SUCCESS('No admin users need fixing. All admin users already have is_staff=True'))
            return
        
        # Update all admin users to have is_staff=True
        admin_users.update(is_staff=True)
        
        self.stdout.write(self.style.SUCCESS(f'Successfully fixed {count} admin user(s)'))
        
        # Display the fixed users
        for user in admin_users:
            self.stdout.write(f'  - {user.username} ({user.email})')
