from django.http import JsonResponse
from django.utils.deprecation import MiddlewareMixin
from .models import Admin, Doctor, Reception, Patient

class RoleBasedAccessMiddleware(MiddlewareMixin):
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        print (request.path)
        public_paths = [
            '/auth/token/',
            '/auth/token/refresh/',
            '/auth/reset-password/',
            '/auth/otp/send/',
            '/auth/otp/verify/',
        ]
        
        if any(request.path.startswith(path) for path in public_paths):
            return self.get_response(request)

        # If user is authenticated, determine their role based on the user model
        if request.user.is_authenticated:
            user = request.user

            if isinstance(user, Admin):
                # Admins have unrestricted access
                return self.get_response(request)

            if isinstance(user, Doctor):
                # Doctors can access `/restricted-to-doctor/` routes
                if request.path.startswith('/restricted-to-doctor/'):
                    return self.get_response(request)
                else:
                    return JsonResponse({'detail': 'Permission denied'}, status=403)

            if isinstance(user, Reception):
                # Reception can access `/restricted-to-reception/` routes
                if request.path.startswith('/restricted-to-reception/'):
                    return self.get_response(request)
                else:
                    return JsonResponse({'detail': 'Permission denied'}, status=403)

            if isinstance(user, Patient):
                # Patients can access `/restricted-to-patient/` routes
                if request.path.startswith('/restricted-to-patient/'):
                    return self.get_response(request)
                else:
                    return JsonResponse({'detail': 'Permission denied'}, status=403)

            # If the user does not match any of the roles
            return JsonResponse({'detail': 'Invalid user type'}, status=403)

        # If user is not authenticated
        return JsonResponse({'detail': 'Authentication required'}, status=401)