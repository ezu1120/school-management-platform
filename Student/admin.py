from django.contrib import admin
from .models import Parent, Student


@admin.register(Parent)
class ParentAdmin(admin.ModelAdmin):
    list_display = ('father_name', 'mother_name', 'father_mobile', 'mother_mobile', 'father_email', 'mother_email')
    search_fields = ('father_name', 'mother_name', 'father_mobile', 'mother_mobile', 'father_email', 'mother_email')
    list_filter = ('father_occupation', 'mother_occupation')
    fieldsets = (
        ('Father Information', {
            'fields': ('father_name', 'father_occupation', 'father_mobile', 'father_email')
        }),
        ('Mother Information', {
            'fields': ('mother_name', 'mother_occupation', 'mother_mobile', 'mother_email')
        }),
        ('Address Information', {
            'fields': ('present_address', 'permanent_address')
        }),
    )


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('student_id', 'first_name', 'last_name', 'student_class', 'section', 'gender', 'joining_date')
    search_fields = ('first_name', 'last_name', 'student_id', 'admission_number')
    list_filter = ('gender', 'student_class', 'section', 'religion', 'joining_date')
    readonly_fields = ('slug',)
    date_hierarchy = 'joining_date'
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('first_name', 'last_name', 'student_id', 'gender', 'date_of_birth', 'religion', 'mobile_number')
        }),
        ('Academic Information', {
            'fields': ('student_class', 'section', 'admission_number', 'joining_date')
        }),
        ('Media', {
            'fields': ('student_image',)
        }),
        ('Parent Information', {
            'fields': ('parent',)
        }),
        ('System', {
            'fields': ('slug',),
            'classes': ('collapse',)
        }),
    )
    
    def get_readonly_fields(self, request, obj=None):
        if obj:  # Editing an existing object
            return self.readonly_fields + ('student_id',)
        return self.readonly_fields
