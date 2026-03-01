from django.shortcuts import redirect
from django.contrib import messages
from functools import wraps


def role_required(*roles):
    """Decorator to restrict views to specific user roles"""
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                messages.error(request, 'Please login to access this page.')
                return redirect('login')
            
            user_roles = []
            if request.user.is_student:
                user_roles.append('student')
            if request.user.is_teacher:
                user_roles.append('teacher')
            if request.user.is_admin:
                user_roles.append('admin')
            
            if any(role in user_roles for role in roles):
                return view_func(request, *args, **kwargs)
            else:
                messages.error(request, 'You do not have permission to access this page.')
                return redirect('index')
        
        return wrapper
    return decorator
