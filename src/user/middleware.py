from django.http import JsonResponse
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.exceptions import AuthenticationFailed
import logging
import re

logger = logging.getLogger(__name__)

class RoleBasedAccessMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.jwt_authenticator = JWTAuthentication()

    def __call__(self, request):
        logger.info(f"Request Headers: {request.headers}")

        # 1) Skip auth for specific open paths:
        if (
            request.path.startswith('/admin')
            or request.path in [
                '/auth/login/',
                '/auth/token/',
                '/auth/token/refresh/',
                '/auth/reset-password/'
            ]
        ):
            return self.get_response(request)

        # 2) Attempt to authenticate user via JWT
        try:
            auth_result = self.jwt_authenticator.authenticate(request)
            if auth_result is not None:
                user, token = auth_result
                request.user = user
                # Determine role
                request.user_role = self.get_user_role(user)
            else:
                return JsonResponse({'detail': 'Authentication required'}, status=401)
        except AuthenticationFailed as e:
            logger.warning(f"Authentication Failed: {e}")
            return JsonResponse({'detail': 'Authentication failed'}, status=401)

        # 3) Enforce role-based checks:
        role = getattr(request, 'user_role', None)
        return self.handle_role_based_access(request, role)

    def get_user_role(self, user):
        """
        Identify the role of the authenticated user.
        """
        if user.is_employee() and user.has_role('admin'):
            return 'Admin'
        elif user.is_employee() and user.has_role('data_entry'):
            return 'DataEntry'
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
        Adjust as needed for your project's new logic.
        """

        # --- Admin / Specialist / Consultant => full access
        if role_instance in ['Admin', 'Specialist', 'Consultant']:
            return self.get_response(request)

        # --- Data Entry => (example) also full access
        #     If you need to restrict them, add logic here
        if role_instance in ['DataEntry', 'SHO']:
            return self.get_response(request)

        # --- Reception => can access only /api/files/*, block everything else
        if role_instance == 'Reception':
            if request.path.startswith('/file/api/') or request.path.startswith('/management/api/') or request.path.startswith('/analysis/'):
                return self.get_response(request)
            return JsonResponse({'detail': 'Permission denied'}, status=403)

        # --- Patient => can access only /restricted-to-patient/* 
        if role_instance == 'Patient':
            if request.path in ['/file/api/reports/patient-report/'] or re.match(r'^/file/api/reports/\d+/generate-pdf/$', request.path):
                return self.get_response(request)
            return JsonResponse({'detail': 'Permission denied'}, status=403)

        # Any unknown or missing role => deny
        return JsonResponse({'detail': 'Invalid user type'}, status=403)