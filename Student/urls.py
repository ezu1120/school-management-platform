from django.urls import  path
from . import views
urlpatterns = [
    # Student-specific pages (must come before generic patterns)
    path('my-fees/', views.my_fees, name='my_fees'),
    path('exam-results/', views.exam_results, name='exam_results'),
    path('time-table/', views.time_table, name='time_table'),
    path('library/', views.library, name='library'),
    
    # Student CRUD operations
    path("add/", views.add_student, name="add_student"),
    path('edit/<str:slug>/', views.edit_student, name='edit_student'),
    path('delete/<str:slug>/', views.delete_student, name='delete_student'),
    path('students/<str:slug>/', views.view_student, name='view_student'),
    path("", views.student_list, name='student_list'),
]
