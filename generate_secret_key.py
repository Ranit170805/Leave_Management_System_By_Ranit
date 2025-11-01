#!/usr/bin/env python
"""
Generate a secure SECRET_KEY for Django
Run this script to generate a new secret key for production use.
"""

from django.core.management.utils import get_random_secret_key

if __name__ == "__main__":
    secret_key = get_random_secret_key()
    print("\n" + "="*70)
    print("DJANGO SECRET KEY GENERATOR")
    print("="*70)
    print("\nYour new SECRET_KEY is:\n")
    print(f"SECRET_KEY = '{secret_key}'")
    print("\n" + "="*70)
    print("\n📋 INSTRUCTIONS:")
    print("1. Copy the SECRET_KEY above")
    print("2. Add it to your .env file as: SECRET_KEY=<key>")
    print("3. Or set as environment variable: set SECRET_KEY=<key>")
    print("4. NEVER commit this key to version control!")
    print("5. Use different keys for dev/staging/production")
    print("\n" + "="*70 + "\n")
