def is_admin_user(user):
    """True if this user can see/manage items across ALL outlets."""
    if not user.is_authenticated:
        return False
    if user.is_superuser:
        return True
    profile = getattr(user, "profile", None)
    return bool(profile and profile.is_admin)


def user_outlet(user):
    """The single Outlet this user is restricted to, or None (admins => None)."""
    profile = getattr(user, "profile", None)
    if profile and not profile.is_admin:
        return profile.outlet
    return None
