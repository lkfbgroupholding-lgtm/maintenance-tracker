from django.contrib.auth.models import User
from django.core.management.base import BaseCommand, CommandError

from accounts.models import UserProfile
from outlets.models import Outlet


class Command(BaseCommand):
    help = (
        "Create (or update) a shared login account for an outlet. "
        "Example: python manage.py create_outlet_login sunway_outlet Sunway --password changeme123"
    )

    def add_arguments(self, parser):
        parser.add_argument("username", type=str, help="Login username for this outlet, e.g. sunway_outlet")
        parser.add_argument("outlet_name", type=str, help="Outlet name (created if it doesn't exist)")
        parser.add_argument("--password", type=str, required=True)

    def handle(self, *args, **options):
        username = options["username"]
        outlet_name = options["outlet_name"]
        password = options["password"]

        outlet, created = Outlet.objects.get_or_create(name=outlet_name)
        if created:
            self.stdout.write(self.style.SUCCESS(f"Created outlet '{outlet_name}'."))

        user, user_created = User.objects.get_or_create(username=username)
        user.set_password(password)
        user.save()

        profile, _ = UserProfile.objects.get_or_create(user=user)
        profile.outlet = outlet
        profile.is_admin = False
        profile.save()

        action = "Created" if user_created else "Updated"
        self.stdout.write(
            self.style.SUCCESS(f"{action} login '{username}' -> outlet '{outlet_name}'.")
        )
