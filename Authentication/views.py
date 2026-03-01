from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .models import CustomUser, PasswordResetRequest
from django.utils import timezone
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.utils.crypto import get_random_string


def signup_view(request):
    # Clear any stale messages when accessing signup page via GET
    if request.method == 'GET':
        storage = messages.get_messages(request)
        storage.used = True
    
    if request.method == 'POST':
        try:
            first_name = request.POST.get('first_name', '').strip()
            last_name = request.POST.get('last_name', '').strip()
            email = request.POST.get('email', '').strip()
            password = request.POST.get('password', '')
            role = request.POST.get('role')
            
            # Validation
            if not all([first_name, last_name, email, password, role]):
                messages.error(request, 'All fields are required.')
                return render(request, 'authentication/register.html')
            
            # Check if user already exists
            if CustomUser.objects.filter(email=email).exists():
                messages.error(request, 'User with this email already exists.')
                return render(request, 'authentication/register.html')
            
            # Create the user
            user = CustomUser.objects.create_user(
                username=email,
                email=email,
                first_name=first_name,
                last_name=last_name,
                password=password,
            )
            
            # Assign the appropriate role
            if role == 'student':
                user.is_student = True
            elif role == 'teacher':
                user.is_teacher = True
            elif role == 'admin':
                user.is_admin = True
            else:
                messages.error(request, 'Invalid role selected.')
                user.delete()  # Clean up the created user
                return render(request, 'authentication/register.html')

            user.save()
            login(request, user)
            messages.success(request, 'Signup successful!')
            
            # Redirect based on role
            if user.is_admin:
                return redirect('admin_dashboard')
            elif user.is_teacher:
                return redirect('teacher_dashboard')
            elif user.is_student:
                return redirect('dashboard')
            else:
                return redirect('index')
                
        except Exception as e:
            messages.error(request, f'An error occurred during signup: {str(e)}')
            
    return render(request, 'authentication/register.html')


def login_view(request):
    # Clear any stale messages when accessing login page via GET
    if request.method == 'GET':
        storage = messages.get_messages(request)
        storage.used = True
    
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        
        if not email or not password:
            messages.error(request, 'Email and password are required.')
            return render(request, 'authentication/login.html')
        
        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)
            # Don't add success message here - it will show on wrong page
            
            # Redirect user based on their role
            if user.is_admin:
                return redirect('admin_dashboard')
            elif user.is_teacher:
                return redirect('teacher_dashboard')
            elif user.is_student:
                return redirect('dashboard')
            else:
                messages.error(request, 'Invalid user role')
                return redirect('index')
            
        else:
            messages.error(request, 'Invalid email or password.')
    return render(request, 'authentication/login.html')


def forgot_password_view(request):
    # Clear any stale messages when accessing forgot password page via GET
    if request.method == 'GET':
        storage = messages.get_messages(request)
        storage.used = True
    
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        
        if not email:
            messages.error(request, 'Email is required.')
            return render(request, 'authentication/forgot-password.html')
        
        user = CustomUser.objects.filter(email=email).first()
        
        if user:
            try:
                # Delete any existing reset requests for this user
                PasswordResetRequest.objects.filter(user=user).delete()
                
                token = get_random_string(32)
                reset_request = PasswordResetRequest.objects.create(user=user, email=email, token=token)
                reset_request.send_reset_email()
                messages.success(request, 'Reset link sent to your email.')
            except Exception as e:
                messages.error(request, 'Failed to send reset email. Please try again.')
        else:
            messages.error(request, 'No account found with this email address.')
    
    return render(request, 'authentication/forgot-password.html')


def reset_password_view(request, token):
    reset_request = PasswordResetRequest.objects.filter(token=token).first()
    
    if not reset_request or not reset_request.is_valid():
        messages.error(request, 'Invalid or expired reset link.')
        return redirect('forgot-password')

    if request.method == 'POST':
        new_password = request.POST.get('new_password', '')
        confirm_password = request.POST.get('confirm_password', '')
        
        if not new_password:
            messages.error(request, 'Password is required.')
            return render(request, 'authentication/reset_password.html', {'token': token})
        
        if new_password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'authentication/reset_password.html', {'token': token})
        
        if len(new_password) < 8:
            messages.error(request, 'Password must be at least 8 characters long.')
            return render(request, 'authentication/reset_password.html', {'token': token})
        
        try:
            reset_request.user.set_password(new_password)
            reset_request.user.save()
            reset_request.delete()  # Clean up the reset request
            messages.success(request, 'Password reset successful. You can now login with your new password.')
            return redirect('login')
        except Exception as e:
            messages.error(request, 'Failed to reset password. Please try again.')

    return render(request, 'authentication/reset_password.html', {'token': token})


def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('index')



def change_password_view(request):
    """View for users to change their password (especially on first login)"""
    if not request.user.is_authenticated:
        return redirect('login')
    
    if request.method == 'POST':
        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')
        
        # Validate inputs
        if not all([current_password, new_password, confirm_password]):
            messages.error(request, 'All fields are required.')
            return render(request, 'authentication/change-password.html')
        
        # Check if new passwords match
        if new_password != confirm_password:
            messages.error(request, 'New passwords do not match.')
            return render(request, 'authentication/change-password.html')
        
        # Check if new password is strong enough
        if len(new_password) < 6:
            messages.error(request, 'Password must be at least 6 characters long.')
            return render(request, 'authentication/change-password.html')
        
        # Verify current password
        if not request.user.check_password(current_password):
            messages.error(request, 'Current password is incorrect.')
            return render(request, 'authentication/change-password.html')
        
        # Change password
        request.user.set_password(new_password)
        request.user.must_change_password = False
        request.user.save()
        
        # Update session to prevent logout
        from django.contrib.auth import update_session_auth_hash
        update_session_auth_hash(request, request.user)
        
        messages.success(request, 'Password changed successfully!')
        
        # Redirect based on user role
        if request.user.is_admin:
            return redirect('admin_dashboard')
        elif request.user.is_teacher:
            return redirect('teacher_dashboard')
        elif request.user.is_student:
            return redirect('dashboard')
        else:
            return redirect('index')
    
    context = {
        'must_change': request.user.must_change_password,
    }
    return render(request, 'authentication/change-password.html', context)
