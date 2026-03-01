from django.urls import path
from . import views

urlpatterns = [
    # Department URLs
    path('departments/', views.department_list, name='department_list'),
    path('departments/add/', views.add_department, name='add_department'),
    path('departments/<str:slug>/', views.view_department, name='view_department'),
    path('departments/edit/<str:slug>/', views.edit_department, name='edit_department'),
    path('departments/delete/<str:slug>/', views.delete_department, name='delete_department'),
    
    # Subject URLs
    path('subjects/', views.subject_list, name='subject_list'),
    path('subjects/add/', views.add_subject, name='add_subject'),
    path('subjects/<str:slug>/', views.view_subject, name='view_subject'),
    path('subjects/edit/<str:slug>/', views.edit_subject, name='edit_subject'),
    path('subjects/delete/<str:slug>/', views.delete_subject, name='delete_subject'),
    
    # Teacher URLs
    path('teachers/', views.teacher_list, name='teacher_list'),
    path('teachers/add/', views.add_teacher, name='add_teacher'),
    path('teachers/<str:slug>/', views.view_teacher, name='view_teacher'),
    path('teachers/edit/<str:slug>/', views.edit_teacher, name='edit_teacher'),
    path('teachers/delete/<str:slug>/', views.delete_teacher, name='delete_teacher'),
    
    # Results Entry URLs
    path('enter-results/', views.enter_results, name='enter_results'),
    path('enter-results/<str:student_slug>/', views.enter_student_result, name='enter_student_result'),
]