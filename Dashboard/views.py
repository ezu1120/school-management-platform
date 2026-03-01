from django.http import HttpResponse, HttpResponseForbidden, JsonResponse
from django.shortcuts import render
from .models import Notification
from .decorators import role_required
from Student.models import Student


def index(request):
    return render(request, "authentication/login.html")


@role_required('student')
def dashboard(request):
    unread_notification = Notification.objects.filter(user=request.user, is_read=False)
    unread_notification_count = unread_notification.count()
    
    context = {
        'unread_notification': unread_notification,
        'unread_notification_count': unread_notification_count,
    }
    
    return render(request, "student/student-dashboard.html", context)


@role_required('admin')
def admin_dashboard(request):
    from Teacher.models import Teacher, Department, Subject
    from Management.models import FeeCollection, Expense, Salary, Event, Exam
    from django.db.models import Sum
    from datetime import datetime, timedelta
    
    # Basic counts
    total_students = Student.objects.count()
    total_teachers = Teacher.objects.count()
    total_departments = Department.objects.count()
    total_subjects = Subject.objects.count()
    
    # Financial data
    total_fees_collected = FeeCollection.objects.aggregate(total=Sum('amount_paid'))['total'] or 0
    total_expenses = Expense.objects.aggregate(total=Sum('amount'))['total'] or 0
    total_salaries = Salary.objects.filter(payment_status='paid').aggregate(total=Sum('net_salary'))['total'] or 0
    
    # This month's data
    current_month = datetime.now().month
    current_year = datetime.now().year
    monthly_fees = FeeCollection.objects.filter(
        payment_date__month=current_month,
        payment_date__year=current_year
    ).aggregate(total=Sum('amount_paid'))['total'] or 0
    
    monthly_expenses = Expense.objects.filter(
        expense_date__month=current_month,
        expense_date__year=current_year
    ).aggregate(total=Sum('amount'))['total'] or 0
    
    # Upcoming events and exams
    upcoming_events = Event.objects.filter(
        start_date__gte=datetime.now(),
        is_active=True
    ).order_by('start_date')[:5]
    
    upcoming_exams = Exam.objects.filter(
        start_date__gte=datetime.now(),
        is_active=True
    ).order_by('start_date')[:5]
    
    # Notifications
    unread_notification = Notification.objects.filter(user=request.user, is_read=False)
    unread_notification_count = unread_notification.count()
    
    # Recent students
    recent_students = Student.objects.select_related('parent').order_by('-joining_date')[:5]
    
    # Recent fee collections
    recent_fees = FeeCollection.objects.select_related('student', 'fee_structure').order_by('-payment_date')[:5]
    
    context = {
        'total_students': total_students,
        'total_teachers': total_teachers,
        'total_departments': total_departments,
        'total_subjects': total_subjects,
        'total_fees_collected': total_fees_collected,
        'total_expenses': total_expenses,
        'total_salaries': total_salaries,
        'monthly_fees': monthly_fees,
        'monthly_expenses': monthly_expenses,
        'upcoming_events': upcoming_events,
        'upcoming_exams': upcoming_exams,
        'unread_notification': unread_notification,
        'unread_notification_count': unread_notification_count,
        'recent_students': recent_students,
        'recent_fees': recent_fees,
    }
    
    return render(request, "admin/admin-dashboard.html", context)


@role_required('teacher')
def teacher_dashboard(request):
    from Teacher.models import Teacher
    
    # Get teacher profile
    try:
        teacher = request.user.teacher
    except Teacher.DoesNotExist:
        teacher = None
    
    total_students = Student.objects.count()
    unread_notification = Notification.objects.filter(user=request.user, is_read=False)
    unread_notification_count = unread_notification.count()
    
    context = {
        'teacher': teacher,
        'total_students': total_students,
        'unread_notification': unread_notification,
        'unread_notification_count': unread_notification_count,
    }
    
    return render(request, "teacher/teacher-dashboard.html", context)


def mark_notification_as_read(request):
    if request.method == 'POST':
        notification = Notification.objects.filter(user=request.user, is_read=False)
        notification.update(is_read=True)
        return JsonResponse({'status': 'success'})
    return HttpResponseForbidden()


def clear_all_notification(request):
    if request.method == "POST":
        notification = Notification.objects.filter(user=request.user)
        notification.delete()
        return JsonResponse({'status': 'success'})
    return HttpResponseForbidden()
