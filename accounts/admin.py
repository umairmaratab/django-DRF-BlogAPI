# accounts/admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin


from .forms import CustomUserCreationForm, CustomUserChangeForm
from .models import CustomUser


# class CustomUserAdmin(UserAdmin):
#     add_form = CustomUserCreationForm
#     form = CustomUserChangeForm
#     model = CustomUser
#     list_display = [
#         "email",
#         "username",
#         "name",
#         "is_staff",
#     ]
#     fieldsets = UserAdmin.fieldsets + ((None, {"fields": ("name",)}),)
#     add_fieldsets = UserAdmin.add_fieldsets + ((None, {"fields": ("name",)}),)

# admin.site.register(CustomUser, CustomUserAdmin)

class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    model = CustomUser
    
    list_display = ["email", "username", "name", "is_staff"]

    # Explicitly declare what fields show on user change form in admin
    fieldsets = (
        (None, {"fields": ("username", "email", "password", "name")}),
        ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
        ("Important dates", {"fields": ("last_login", "date_joined")}),
    )

    # Explicitly declare what fields show on user creation form in admin
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": ("username", "password1", "password2", "name"),
            },
        ),
    )

admin.site.register(CustomUser, CustomUserAdmin)
