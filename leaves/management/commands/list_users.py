from django.core.management.base import BaseCommand
from leaves.models import CustomUser


class Command(BaseCommand):
    help = 'List all users in the system'

    def handle(self, *args, **kwargs):
        users = CustomUser.objects.all().order_by('username')
        
        self.stdout.write(self.style.SUCCESS(f'\n=== All Users in System ===\n'))
        
        if not users:
            self.stdout.write(self.style.WARNING('No users found!'))
            return
        
        admin_users = []
        regular_users = []
        
        for user in users:
            is_admin = user.is_admin or user.is_staff or user.is_superuser
            user_info = f'{user.username} - {user.get_full_name()} ({user.email})'
            
            if is_admin:
                admin_users.append(user_info)
            else:
                regular_users.append(user_info)
        
        if admin_users:
            self.stdout.write(self.style.SUCCESS('\n=== ADMIN USERS ==='))
            for info in admin_users:
                self.stdout.write(f'  [ADMIN] {info}')
        
        if regular_users:
            self.stdout.write(self.style.WARNING('\n=== REGULAR USERS ==='))
            for info in regular_users:
                self.stdout.write(f'  [USER] {info}')
        
        self.stdout.write(f'\nTotal: {users.count()} users ({len(admin_users)} admins, {len(regular_users)} regular)')
        
        if not admin_users:
            self.stdout.write(self.style.ERROR('\n[WARNING] No admin users found!'))
            if regular_users:
                first_user = users.first().username
                self.stdout.write(self.style.WARNING(f'\nTo make {first_user} an admin, run:'))
                self.stdout.write(f'  python manage.py make_admin {first_user}')
