from django.contrib import admin
from .models import Department, Subject, Teacher


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'head_of_department', 'created_at')
    search_fields = ('name', 'description')
    list_filter = ('created_at',)
    readonly_fields = ('slug', 'created_at')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'department', 'credits', 'created_at')
    search_fields = ('name', 'code', 'description')
    list_filter = ('department', 'credits', 'created_at')
    readonly_fields = ('slug', 'created_at')


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'employee_id', 'department', 'joining_date', 'is_active')
    search_fields = ('user__first_name', 'user__last_name', 'employee_id')
    list_filter = ('department', 'is_active', 'joining_date')
    readonly_fields = ('slug',)
    filter_horizontal = ('subjects',)
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('user', 'employee_id', 'phone', 'address', 'profile_image')
        }),
        ('Professional Information', {
            'fields': ('department', 'subjects', 'qualification', 'experience_years', 'joining_date', 'salary')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('System', {
            'fields': ('slug',),
            'classes': ('collapse',)
        }),
    )