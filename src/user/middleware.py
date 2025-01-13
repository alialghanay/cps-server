from django.http import JsonResponse
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.exceptions import AuthenticationFailed
import logging

logger = logging.getLogger(__name__)

class RoleBasedAccessMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.jwt_authenticator = JWTAuthentication()

    def __call__(self, request):
        logger.info(f"Request Headers: {request.headers}")
        
        # Skip authentication for specific paths
        if request.path.startswith('/admin') or request.path in ['/auth/login/', '/auth/token/', '/auth/token/refresh/', '/auth/reset-password/']:
            return self.get_response(request)

        try:
            # Authenticate the user
            auth_result = self.jwt_authenticator.authenticate(request)
            if auth_result is not None:
                user, token = auth_result
                request.user = user
                # Identify user role dynamically
                request.user_role = self.get_user_role(user)
            else:
                return JsonResponse({'detail': 'Authentication required'}, status=401)
        except AuthenticationFailed as e:
            logger.warning(f"Authentication Failed: {e}")
            return JsonResponse({'detail': 'Authentication failed'}, status=401)

        # Role-based access control
        return self.handle_role_based_access(request, getattr(request, 'user_role', None))

    def get_user_role(self, user):
        """
        Identify the role of the authenticated user.
        """
        if user.is_employee() and user.has_role('admin'):
            return 'Admin'
        elif user.is_employee() and user.has_role('data_entry'):
            return 'Data Entry'
        elif user.is_employee() and user.has_role('reception'):
            return 'Reception'
        elif user.is_doctor() and user.has_role('sho'):
            return 'SHO'
        elif user.is_doctor() and user.has_role('specialist'):
            return 'Specialist'
        elif user.is_doctor() and user.has_role('consultant'):
            return 'Consultant'
        elif user.is_patient():
            return 'Patient'
        else:
            logger.warning(f"Unknown role for user: {user}")
            return None

    def handle_role_based_access(self, request, role_instance):
        """
        Enforce role-based access control based on user roles.
        """
        if role_instance == 'Admin' or role_instance == 'Consultant':
            # Admins have unrestricted access
            return self.get_response(request)
        
        if role_instance == 'Consultant':
            # Doctors can access `/restricted-to-doctor/` routes
            if request.path.startswith('/restricted-to-doctor/'):
                return self.get_response(request)
            return JsonResponse({'detail': 'Permission denied'}, status=403)

        if role_instance == 'Reception':
            if request.path in (['/file/file-reception/']) or (request.path.startswith('/management/api/') and request.method == 'GET'):
                return self.get_response(request)
            return JsonResponse({'detail': 'Permission denied'}, status=403)

        if role_instance == 'Patient':
            # Patients can access `/restricted-to-patient/` routes
            if request.path.startswith('/restricted-to-patient/'):
                return self.get_response(request)
            return JsonResponse({'detail': 'Permission denied'}, status=403)

        # Invalid user role
        return JsonResponse({'detail': 'Invalid user type'}, status=403)