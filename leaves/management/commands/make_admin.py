from django.core.management.base import BaseCommand
from leaves.models import CustomUser


class Command(BaseCommand):
    help = 'Make a user an administrator'

    def add_arguments(self, parser):
        parser.add_argument('username', type=str, help='Username of the user to make admin')

    def handle(self, *args, **kwargs):
        username = kwargs['username']
        
        try:
            user = CustomUser.objects.get(username=username)
            user.is_admin = True
            user.is_staff = True
            user.is_superuser = True
            user.save()
            
            self.stdout.write(
                self.style.SUCCESS(
                    f'Successfully made {user.username} ({user.get_full_name()}) an administrator!'
                )
            )
        except CustomUser.DoesNotExist:
            self.stdout.write(
                self.style.ERROR(f'User "{username}" not found.')
            )
