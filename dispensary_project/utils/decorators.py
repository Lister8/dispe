from django.contrib.auth.decorators import user_passes_test
from django.core.exceptions import PermissionDenied

def role_required(role):
    """
    Decorator for views that checks whether a user has a specific role.
    Usage: @role_required('doctor')
    Assumes user.profile.role exists.
    """
    def check_role(user):
        return user.is_authenticated and hasattr(user, 'profile') and user.profile.role == role
    return user_passes_test(check_role, login_url='login')

def roles_required(*roles):
    """
    Decorator for views that checks whether a user has one of several roles.
    Usage: @roles_required('doctor', 'nurse')
    """
    def check_roles(user):
        return user.is_authenticated and hasattr(user, 'profile') and user.profile.role in roles
    return user_passes_test(check_roles, login_url='login')

def superuser_required(view_func):
    """
    Decorator for views that allows only superusers.
    Usage: @superuser_required
    """
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_superuser:
            raise PermissionDenied
        return view_func(request, *args, **kwargs)
    return _wrapped_view