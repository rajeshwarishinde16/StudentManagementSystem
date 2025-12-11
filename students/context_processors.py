"""
Context processors to add variables to all templates
"""
from .mongodb import get_user_profile


def user_role(request):
    """Add user role to all template contexts"""
    if request.user.is_authenticated:
        profile = get_user_profile(request.user.username)
        return {
            'user_role': profile.get('role') if profile else None,
            'is_admin': profile.get('role') == 'admin' if profile else False,
            'is_teacher': profile.get('role') == 'teacher' if profile else False,
            'is_student': profile.get('role') == 'student' if profile else False,
        }
    return {
        'user_role': None,
        'is_admin': False,
        'is_teacher': False,
        'is_student': False,
    }

