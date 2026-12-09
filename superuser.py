import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from accounts.models import User

email = 'admin@careloopcx.com'
password = 'CareLoopAdmin2026!'

if User.objects.filter(email=email).exists():
    user = User.objects.get(email=email)
    user.set_password(password)
    user.is_staff = True
    user.is_superuser = True
    user.is_verified = True
    user.email_verified = True
    user.first_name = 'Admin'
    user.last_name = 'User'
    user.save()
    print(f'UPDATED existing staff account: {email}')
else:
    User.objects.create_superuser(
        username=email,
        email=email,
        password=password,
        first_name='Admin',
        last_name='User',
        is_staff=True,
        is_superuser=True,
        is_verified=True,
        email_verified=True,
    )
    print(f'CREATED new staff account: {email}')

print(f'Login: {email} / {password}')
