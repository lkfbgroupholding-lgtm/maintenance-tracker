from django.conf import settings
from django.db import models

from outlets.models import Outlet


class UserProfile(models.Model):
    """
    Extends Django's built-in User with outlet-level access control.

    - Admin accounts (is_admin=True, typically also is_superuser) can see and
      manage items across ALL outlets.
    - Outlet accounts are tied to exactly one Outlet and can only see/manage
      that outlet's items. These are meant to be shared logins used by all
      staff at that outlet (e.g. username "sunway_outlet").
    """

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile"
    )
    outlet = models.ForeignKey(
        Outlet,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="profiles",
        help_text="Leave blank for admin accounts.",
    )
    is_admin = models.BooleanField(
        default=False,
        help_text="Admin accounts can view and manage items across all outlets.",
    )

    def __str__(self):
        if self.is_admin:
            return f"{self.user.username} (admin)"
        return f"{self.user.username} ({self.outlet})"
