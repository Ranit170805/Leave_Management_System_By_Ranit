from django.core.management.base import BaseCommand
from django.utils import timezone
from leaves.models import CustomUser, LeaveCategory, LeaveBalance


class Command(BaseCommand):
    help = 'Create leave balances for all users based on active leave categories'

    def handle(self, *args, **kwargs):
        current_year = timezone.now().year
        categories = LeaveCategory.objects.filter(is_active=True)
        users = CustomUser.objects.filter(is_active=True)
        
        if not categories.exists():
            self.stdout.write(
                self.style.ERROR('No active leave categories found. Run populate_leave_types first.')
            )
            return
        
        created_count = 0
        skipped_count = 0
        
        for user in users:
            self.stdout.write(f'\nProcessing user: {user.username}')
            
            for category in categories:
                balance, created = LeaveBalance.objects.get_or_create(
                    user=user,
                    leave_category=category,
                    year=current_year,
                    defaults={
                        'total_days': category.default_days,
                        'used_days': 0,
                        'remaining_days': category.default_days
                    }
                )
                
                if created:
                    created_count += 1
                    self.stdout.write(
                        self.style.SUCCESS(
                            f'  [+] Created balance: {category.name} - {category.default_days} days'
                        )
                    )
                else:
                    skipped_count += 1
                    self.stdout.write(
                        self.style.NOTICE(
                            f'  [-] Already exists: {category.name}'
                        )
                    )
        
        self.stdout.write('')
        self.stdout.write(
            self.style.SUCCESS(
                f'Done! Created {created_count} leave balances, Skipped {skipped_count} existing.'
            )
        )
