import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = "Bootstrap an admin superuser using environment variables."

    def handle(self, *args, **options):
        username = os.getenv("ADMIN_BOOTSTRAP_USERNAME", "").strip()
        password = os.getenv("ADMIN_BOOTSTRAP_PASSWORD", "")
        email = os.getenv("ADMIN_BOOTSTRAP_EMAIL", "").strip()
        if not username or not password:
            raise CommandError(
                "Set ADMIN_BOOTSTRAP_USERNAME and ADMIN_BOOTSTRAP_PASSWORD "
                "before bootstrapping the admin user."
            )

        user_model = get_user_model()
        user, created = user_model.objects.get_or_create(
            username=username,
            defaults={
                "email": email,
                "is_staff": True,
                "is_superuser": True,
            },
        )

        user.email = email
        user.is_staff = True
        user.is_superuser = True
        user.set_password(password)
        user.save()

        action = "created" if created else "updated"
        self.stdout.write(
            self.style.SUCCESS(f"Admin superuser '{username}' {action}.")
        )