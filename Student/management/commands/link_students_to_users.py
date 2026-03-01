from django.core.management.base import BaseCommand
from Student.models import Student
from Authentication.models import CustomUser


class Command(BaseCommand):
    help = 'Link existing students to their user accounts'

    def handle(self, *args, **kwargs):
        students = Student.objects.filter(user__isnull=True)
        linked_count = 0
        not_found_count = 0
        
        for student in students:
            try:
                # Try to find user by student_id as username
                user = CustomUser.objects.get(username=student.student_id, is_student=True)
                student.user = user
                student.save()
                linked_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Linked student {student.student_id} to user {user.username}')
                )
            except CustomUser.DoesNotExist:
                not_found_count += 1
                self.stdout.write(
                    self.style.WARNING(f'✗ No user found for student {student.student_id}')
                )
            except CustomUser.MultipleObjectsReturned:
                self.stdout.write(
                    self.style.ERROR(f'✗ Multiple users found for student {student.student_id}')
                )
        
        self.stdout.write(
            self.style.SUCCESS(f'\n=== Summary ===')
        )
        self.stdout.write(
            self.style.SUCCESS(f'Students linked: {linked_count}')
        )
        self.stdout.write(
            self.style.WARNING(f'Students without users: {not_found_count}')
        )
        
        if not_found_count > 0:
            self.stdout.write(
                self.style.WARNING(f'\nNote: Students without user accounts need to be created manually.')
            )
