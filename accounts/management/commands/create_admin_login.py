from django.contrib.auth.models import User

from django.core.management.base import BaseCommand

from accounts.models import UserProfile


class Command(BaseCommand):
    help = (
        "Create (or update) an admin login that can see/manage items across ALL outlets. "
        "Example: python manage.py create_admin_login owner --password changeme123"
    )

    def add_arguments(self, parser):
        parser.add_argument("username", type=str)
        parser.add_argument("--password", type=str, required=True)

    def handle(self, *args, **options):
        username = options["username"]
        password = options["password"]

        user, created = User.objects.get_or_create(username=username)
        user.set_password(password)
        user.is_staff = True
        user.is_superuser = True
        user.save()

        profile, _ = UserProfile.objects.get_or_create(user=user)
        profile.outlet = None
        profile.is_admin = True
        profile.save()

        action = "Created" if created else "Updated"
        self.stdout.write(self.style.SUCCESS(f"{action} admin login '{username}'."))
