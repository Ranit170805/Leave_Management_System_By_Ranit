#!/usr/bin/env python
"""
Reset admin password
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'leave_management.settings')
django.setup()

from leaves.models import CustomUser

# Username to reset
username = 'admin'
new_password = 'admin123'

try:
    user = CustomUser.objects.get(username=username)
    user.set_password(new_password)
    user.save()
    print(f"[OK] Password reset successfully for user: {username}")
    print(f"  Username: {username}")
    print(f"  New Password: {new_password}")
    print(f"\nYou can now login at: http://127.0.0.1:8000/django-admin/")
except CustomUser.DoesNotExist:
    print(f"[ERROR] User '{username}' not found!")
    print("Available users:")
    for u in CustomUser.objects.all():
        print(f"  - {u.username}")
