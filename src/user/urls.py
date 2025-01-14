from django.urls import path, include
from rest_framework.routers import DefaultRouter
from user.views import (
    EmployeeViewSet,
    DataEntryNamesViewSet,
    DoctorViewSet,
    ShoNamesViewSet,
    PatientViewSet,
    TokenObtainPairFormView,
    TokenRefreshFormView,
    ToggleUserStatusView,
    ResetPasswordView,
)

# Register ViewSets with the router
router = DefaultRouter()
router.register(r'employees', EmployeeViewSet, basename='employee')
router.register(r'data-entry-names', DataEntryNamesViewSet, basename='data-entry-name')
router.register(r'doctors', DoctorViewSet, basename='doctor')
router.register(r'sho-names', ShoNamesViewSet, basename='sho-name')
router.register(r'patients', PatientViewSet, basename='patient')

# Define URL patterns
urlpatterns = [
    # API routes for user role management
    path('api/', include(router.urls)),

    # Authentication routes
    path('login/', TokenObtainPairFormView.as_view(), name='token_obtain_pair'),
    path('refresh/', TokenRefreshFormView.as_view(), name='token_refresh'),
    path('reset-password/', ResetPasswordView.as_view(), name='reset_password'),

    # User status toggle route
    path('user/<int:user_id>/toggle-status/', ToggleUserStatusView.as_view(), name='toggle_user_status'),
]