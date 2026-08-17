from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User

from .models import UserProfile


class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False
    verbose_name_plural = "Profile (outlet / admin access)"


class CustomUserAdmin(UserAdmin):
    inlines = (UserProfileInline,)
    list_display = ("username", "email", "is_staff", "get_outlet", "get_is_admin")

    def get_outlet(self, obj):
        return getattr(getattr(obj, "profile", None), "outlet", None)

    get_outlet.short_description = "Outlet"

    def get_is_admin(self, obj):
        return getattr(getattr(obj, "profile", None), "is_admin", False)

    get_is_admin.short_description = "App Admin"
    get_is_admin.boolean = True


admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)
