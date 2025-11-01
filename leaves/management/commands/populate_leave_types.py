from django.core.management.base import BaseCommand
from leaves.models import LeaveCategory


class Command(BaseCommand):
    help = 'Populate database with default leave categories'

    def handle(self, *args, **kwargs):
        leave_types = [
            {
                'name': 'Annual Leave',
                'description': 'Regular annual vacation leave for all employees',
                'default_days': 20,
            },
            {
                'name': 'Sick Leave',
                'description': 'Leave taken when employee is sick or needs medical attention',
                'default_days': 10,
            },
            {
                'name': 'Emergency Leave',
                'description': 'Leave for urgent personal or family emergencies',
                'default_days': 5,
            },
            {
                'name': 'Casual Leave',
                'description': 'Short-term leave for personal matters',
                'default_days': 12,
            },
            {
                'name': 'Maternity Leave',
                'description': 'Leave for maternity purposes',
                'default_days': 90,
            },
            {
                'name': 'Paternity Leave',
                'description': 'Leave for paternity purposes',
                'default_days': 15,
            },
            {
                'name': 'Study Leave',
                'description': 'Leave for educational or training purposes',
                'default_days': 10,
            },
            {
                'name': 'Bereavement Leave',
                'description': 'Leave due to death of family member',
                'default_days': 7,
            },
        ]

        created_count = 0
        updated_count = 0

        for leave_type in leave_types:
            category, created = LeaveCategory.objects.get_or_create(
                name=leave_type['name'],
                defaults={
                    'description': leave_type['description'],
                    'default_days': leave_type['default_days'],
                    'is_active': True
                }
            )
            
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'[+] Created: {category.name} ({category.default_days} days)')
                )
            else:
                # Update existing category if needed
                if category.description != leave_type['description'] or \
                   category.default_days != leave_type['default_days']:
                    category.description = leave_type['description']
                    category.default_days = leave_type['default_days']
                    category.save()
                    updated_count += 1
                    self.stdout.write(
                        self.style.WARNING(f'[*] Updated: {category.name}')
                    )
                else:
                    self.stdout.write(
                        self.style.NOTICE(f'[-] Already exists: {category.name}')
                    )

        self.stdout.write('')
        self.stdout.write(
            self.style.SUCCESS(
                f'Done! Created {created_count}, Updated {updated_count} leave categories.'
            )
        )
