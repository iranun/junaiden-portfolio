"""Offline admin password recovery — no email needed.

Usage:
    python manage.py reset_admin_password
    python manage.py reset_admin_password --new-password "MyNewPass123!"
"""
import getpass

from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = "Reset the portfolio admin password directly (for forgotten passwords)."

    def add_arguments(self, parser):
        parser.add_argument("--username", default="admin", help="Admin username (default: admin)")
        parser.add_argument("--email", default="", help="Email when creating a new admin")
        parser.add_argument("--new-password", default="", help="New password (skips prompt)")

    def handle(self, *args, **options):
        User = get_user_model()
        username = options["username"]
        password = options["new_password"]

        if not password:
            password = getpass.getpass("Bagong admin password: ")
            confirm = getpass.getpass("Ulitin ang password: ")
            if password != confirm:
                raise CommandError("Hindi tugma ang passwords. Subukan ulit.")

        try:
            validate_password(password)
        except ValidationError as exc:
            raise CommandError("Mahina ang password: " + "; ".join(exc.messages))

        user, created = User.objects.get_or_create(
            username=username,
            defaults={"email": options["email"], "is_staff": True, "is_superuser": True},
        )
        user.set_password(password)
        user.is_staff = True
        user.is_superuser = True
        user.is_active = True
        user.save()

        action = "Nilikha" if created else "Na-reset"
        self.stdout.write(
            self.style.SUCCESS(
                f"{action} ang admin account '{username}'. Pwede ka nang mag-login sa /admin/"
            )
        )
