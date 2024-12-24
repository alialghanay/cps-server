from django.http import JsonResponse
from django.utils.deprecation import MiddlewareMixin

class RoleBasedAccessMiddleware(MiddlewareMixin):
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Allow access to the admin or login views without restrictions
        if request.path.startswith('/admin') or request.path.startswith('/auth'):
            return self.get_response(request)

        # If user is authenticated, apply role-based restrictions
        if request.user.is_authenticated:
            if request.user.role == 'admin':
                return self.get_response(request)
            elif request.user.role == 'reception' and not request.path.startswith('/restricted-to-reception/'):
                return JsonResponse({'detail': 'Permission denied'}, status=403)
            elif request.user.role == 'doctor' and not request.path.startswith('/restricted-to-doctor/'):
                return JsonResponse({'detail': 'Permission denied'}, status=403)
            elif request.user.role == 'patient' and not request.path.startswith('/restricted-to-patient/'):
                return JsonResponse({'detail': 'Permission denied'}, status=403)
        
        # If user is not authenticated
        return JsonResponse({'detail': 'Authentication required'}, status=401)