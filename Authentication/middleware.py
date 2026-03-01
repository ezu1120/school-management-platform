from django.shortcuts import redirect
from django.urls import reverse


class PasswordChangeMiddleware:
    """
    Middleware to force users to change their password on first login
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # URLs that should be accessible even when password change is required
        allowed_urls = [
            reverse('change_password'),
            reverse('logout'),
            '/static/',
            '/media/',
        ]
        
        # Check if user is authenticated and must change password
        if request.user.is_authenticated and hasattr(request.user, 'must_change_password'):
            if request.user.must_change_password:
                # Allow access to change password page and logout
                current_path = request.path
                if not any(current_path.startswith(url) for url in allowed_urls):
                    return redirect('change_password')
        
        response = self.get_response(request)
        return response
