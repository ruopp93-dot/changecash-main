from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth import get_user_model
import os


class Command(BaseCommand):
    help = 'Set password for a superuser non-interactively. Usage: manage.py set_admin_password --username USER --password PASS'

    def add_arguments(self, parser):
        parser.add_argument('--username', type=str, help='Username of the superuser')
        parser.add_argument('--password', type=str, help='New password')

    def handle(self, *args, **options):
        username = options.get('username') or os.environ.get('ADMIN_USERNAME')
        password = options.get('password') or os.environ.get('ADMIN_PASSWORD')

        if not username or not password:
            raise CommandError('Provide --username and --password or set ADMIN_USERNAME and ADMIN_PASSWORD env vars')

        User = get_user_model()
        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            raise CommandError(f'User with username {username} does not exist')

        user.set_password(password)
        user.save()
        self.stdout.write(self.style.SUCCESS(f'Password for user "{username}" updated successfully'))
