from django.urls import path
from . import views

urlpatterns = [
    # Holiday URLs
    path('holidays/', views.holiday_list, name='holiday_list'),
    path('holidays/add/', views.add_holiday, name='add_holiday'),
    path('holidays/edit/<str:slug>/', views.edit_holiday, name='edit_holiday'),
    path('holidays/delete/<str:slug>/', views.delete_holiday, name='delete_holiday'),
    
    # Event URLs
    path('events/', views.event_list, name='event_list'),
    path('events/add/', views.add_event, name='add_event'),
    path('events/edit/<str:slug>/', views.edit_event, name='edit_event'),
    path('events/delete/<str:slug>/', views.delete_event, name='delete_event'),
    
    # Exam URLs
    path('exams/', views.exam_list, name='exam_list'),
    path('exams/add/', views.add_exam, name='add_exam'),
    path('exams/edit/<str:slug>/', views.edit_exam, name='edit_exam'),
    path('exams/delete/<str:slug>/', views.delete_exam, name='delete_exam'),
    
    # Expense URLs
    path('expenses/', views.expense_list, name='expense_list'),
    path('expenses/add/', views.add_expense, name='add_expense'),
    path('expenses/edit/<str:slug>/', views.edit_expense, name='edit_expense'),
    path('expenses/delete/<str:slug>/', views.delete_expense, name='delete_expense'),
    
    # Fee Structure URLs
    path('fee-structures/', views.fee_structure_list, name='fee_structure_list'),
    path('fee-structures/add/', views.add_fee_structure, name='add_fee_structure'),
    path('fee-structures/edit/<str:slug>/', views.edit_fee_structure, name='edit_fee_structure'),
    path('fee-structures/delete/<str:slug>/', views.delete_fee_structure, name='delete_fee_structure'),
    
    # Fee Collection URLs
    path('fee-collections/', views.fee_collection_list, name='fee_collection_list'),
    path('fee-collections/add/', views.add_fee_collection, name='add_fee_collection'),
    path('fee-collections/edit/<str:slug>/', views.edit_fee_collection, name='edit_fee_collection'),
    path('fee-collections/delete/<str:slug>/', views.delete_fee_collection, name='delete_fee_collection'),
    
    # Salary URLs
    path('salaries/', views.salary_list, name='salary_list'),
    path('salaries/add/', views.add_salary, name='add_salary'),
    path('salaries/edit/<str:slug>/', views.edit_salary, name='edit_salary'),
    path('salaries/delete/<str:slug>/', views.delete_salary, name='delete_salary'),
]
