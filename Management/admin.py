from django.contrib import admin
from .models import (
    Holiday, Event, FeeStructure, FeeCollection, 
    Expense, Salary, Exam
)


@admin.register(Holiday)
class HolidayAdmin(admin.ModelAdmin):
    list_display = ('name', 'date', 'is_active', 'created_at')
    list_filter = ('is_active', 'date')
    search_fields = ('name', 'description')
    readonly_fields = ('slug', 'created_at')


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'event_type', 'start_date', 'end_date', 'location', 'is_active')
    list_filter = ('event_type', 'is_active', 'start_date')
    search_fields = ('title', 'description', 'location')
    readonly_fields = ('slug', 'created_at')


@admin.register(FeeStructure)
class FeeStructureAdmin(admin.ModelAdmin):
    list_display = ('fee_type', 'class_name', 'amount', 'is_active')
    list_filter = ('fee_type', 'class_name', 'is_active')
    search_fields = ('class_name', 'description')
    readonly_fields = ('slug', 'created_at')


@admin.register(FeeCollection)
class FeeCollectionAdmin(admin.ModelAdmin):
    list_display = ('receipt_number', 'student', 'amount_paid', 'payment_date', 'payment_status')
    list_filter = ('payment_status', 'payment_method', 'payment_date')
    search_fields = ('receipt_number', 'student__first_name', 'student__last_name')
    readonly_fields = ('slug', 'created_at')


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'amount', 'expense_date', 'created_by')
    list_filter = ('category', 'expense_date')
    search_fields = ('title', 'description', 'receipt_number')
    readonly_fields = ('slug', 'created_at')


@admin.register(Salary)
class SalaryAdmin(admin.ModelAdmin):
    list_display = ('teacher', 'month', 'year', 'net_salary', 'payment_status', 'payment_date')
    list_filter = ('payment_status', 'year', 'month')
    search_fields = ('teacher__user__first_name', 'teacher__user__last_name')
    readonly_fields = ('slug', 'created_at', 'net_salary')


@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ('name', 'exam_type', 'class_name', 'start_date', 'end_date', 'is_active')
    list_filter = ('exam_type', 'class_name', 'is_active', 'start_date')
    search_fields = ('name', 'class_name', 'description')
    readonly_fields = ('slug', 'created_at')