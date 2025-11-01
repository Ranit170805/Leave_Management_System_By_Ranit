#!/usr/bin/env python
"""
Quick script to create a superuser for the admin interface
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'leave_management.settings')
django.setup()

from leaves.models import CustomUser

# Check if admin already exists
username = 'admin'
email = 'admin@example.com'
password = 'admin123'

if CustomUser.objects.filter(username=username).exists():
    print(f"[OK] Admin user '{username}' already exists!")
    user = CustomUser.objects.get(username=username)
    print(f"  Email: {user.email}")
    print(f"  Is Admin: {user.is_admin}")
    print(f"  Is Staff: {user.is_staff}")
else:
    # Create superuser
    user = CustomUser.objects.create_superuser(
        username=username,
        email=email,
        password=password,
        first_name='Admin',
        last_name='User'
    )
    user.is_admin = True
    user.save()
    print(f"[OK] Superuser created successfully!")
    print(f"  Username: {username}")
    print(f"  Password: {password}")
    print(f"  Email: {email}")

print("\nAccess the admin interface at: http://127.0.0.1:8000/admin/")
