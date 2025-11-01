from django.core.management.base import BaseCommand
from leaves.models import CustomUser


class Command(BaseCommand):
    help = 'Check user admin status'

    def add_arguments(self, parser):
        parser.add_argument('username', type=str, help='Username to check')

    def handle(self, *args, **kwargs):
        username = kwargs['username']
        
        try:
            user = CustomUser.objects.get(username=username)
            
            self.stdout.write(self.style.SUCCESS(f'\n=== User Information ==='))
            self.stdout.write(f'Username: {user.username}')
            self.stdout.write(f'Full Name: {user.get_full_name()}')
            self.stdout.write(f'Email: {user.email}')
            self.stdout.write(f'Employee ID: {user.employee_id or "N/A"}')
            self.stdout.write(f'Department: {user.department or "N/A"}')
            self.stdout.write(f'Position: {user.position or "N/A"}')
            self.stdout.write(f'\n=== Admin Status ===')
            self.stdout.write(f'is_admin: {user.is_admin}')
            self.stdout.write(f'is_staff: {user.is_staff}')
            self.stdout.write(f'is_superuser: {user.is_superuser}')
            self.stdout.write(f'is_active: {user.is_active}')
            
            if user.is_admin or user.is_staff or user.is_superuser:
                self.stdout.write(self.style.SUCCESS(f'\n✅ {username} HAS admin access!'))
            else:
                self.stdout.write(self.style.ERROR(f'\n❌ {username} DOES NOT have admin access!'))
                self.stdout.write(self.style.WARNING(f'\nRun: python manage.py make_admin {username}'))
                
        except CustomUser.DoesNotExist:
            self.stdout.write(
                self.style.ERROR(f'User "{username}" not found.')
            )
