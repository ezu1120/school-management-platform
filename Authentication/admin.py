from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DefaultUserAdmin
from .models import CustomUser, PasswordResetRequest


class CustomUserAdmin(DefaultUserAdmin):
    # Fields shown in the admin detail view
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'email')}),
        ('Roles', {'fields': ('is_student', 'is_teacher', 'is_admin')}),
        ('Permissions', {'fields': (
            'is_active', 'is_staff', 'is_superuser', 'is_authorized'
        )}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )

    # Fields shown in the "add user" form
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2',
                       'is_authorized', 'is_student', 'is_teacher', 'is_admin'),
        }),
    )

    # Columns in the list view
    list_display = (
        'username', 'email', 'first_name', 'last_name', 'is_authorized',
        'is_student', 'is_teacher', 'is_admin', 'is_staff', 'is_superuser'
    )

    # Filters in the list view
    list_filter = ('is_student', 'is_teacher', 'is_admin',
                   'is_authorized', 'is_staff', 'is_superuser', 'date_joined')

    # Limit queryset for non-superusers (optional)
    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        if request.user.is_superuser:
            return queryset
        return queryset.filter(is_superuser=False)


@admin.register(PasswordResetRequest)
class PasswordResetRequestAdmin(admin.ModelAdmin):
    list_display = ('user', 'email', 'created_at', 'is_valid_display')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'user__email', 'email')
    readonly_fields = ('token', 'created_at')
    date_hierarchy = 'created_at'
    
    def is_valid_display(self, obj):
        return obj.is_valid()
    is_valid_display.boolean = True
    is_valid_display.short_description = 'Is Valid'


# Register the CustomUser model
admin.site.register(CustomUser, CustomUserAdmin)