"""
Custom decorators for role-based access control
"""
from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .mongodb import get_user_profile


def role_required(*allowed_roles):
    """
    Decorator to check if user has required role
    Usage: @role_required('admin', 'teacher')
    """
    def decorator(view_func):
        @wraps(view_func)
        @login_required
        def wrapper(request, *args, **kwargs):
            # Get user profile from MongoDB
            profile = get_user_profile(request.user.username)
            
            if not profile:
                messages.error(request, 'User profile not found. Please contact administrator.')
                return redirect('home')
            
            # Check if user has required role
            if profile.get('role') not in allowed_roles:
                messages.error(request, f'Access denied! This feature requires {" or ".join(allowed_roles)} role.')
                return redirect('permission_denied')
            
            # Add profile to request for easy access in views
            request.user_profile = profile
            return view_func(request, *args, **kwargs)
        
        return wrapper
    return decorator


def admin_required(view_func):
    """Decorator for admin-only views"""
    return role_required('admin')(view_func)


def teacher_or_admin_required(view_func):
    """Decorator for teacher and admin views"""
    return role_required('admin', 'teacher')(view_func)


def student_required(view_func):
    """Decorator for student-only views"""
    return role_required('student')(view_func)


def get_user_role(request):
    """Helper function to get user's role"""
    if not request.user.is_authenticated:
        return None
    
    profile = get_user_profile(request.user.username)
    return profile.get('role') if profile else None


def has_permission(request, required_roles):
    """Check if user has one of the required roles"""
    user_role = get_user_role(request)
    return user_role in required_roles if user_role else False

