from django.urls import path, include
from django.contrib.auth import views as auth_views
from rest_framework.routers import DefaultRouter
from user.views import (
    AdminViewSet,
    ReceptionViewSet,
    DoctorViewSet,
    PatientViewSet,
    TokenObtainPairFormView,
    TokenRefreshFormView,
    SendOTPView,
    VerifyOTPView,
    ToggleUserStatusView,
    ResetPasswordView,
    StaffListView,
)

# Register ViewSets with the router
router = DefaultRouter()
router.register(r'admins', AdminViewSet, basename='admin')
router.register(r'receptions', ReceptionViewSet, basename='reception')
router.register(r'doctors', DoctorViewSet, basename='doctor')
router.register(r'patients', PatientViewSet, basename='patient')

# Define URL patterns
urlpatterns = [
    # API routes for user role management
    path('api/', include(router.urls)),

    # Authentication routes
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('reset-password/', ResetPasswordView.as_view(), name='reset_password'),


    # Token management routes
    path('token/', TokenObtainPairFormView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshFormView.as_view(), name='token_refresh'),

    # OTP routes
    path('otp/send/', SendOTPView.as_view(), name='send_otp'),
    path('otp/verify/', VerifyOTPView.as_view(), name='verify_otp'),

    # User status toggle route
    path('user/<int:user_id>/toggle-status/', ToggleUserStatusView.as_view(), name='toggle_user_status'),

    path('api/staff/', StaffListView.as_view(), name='staff-list'),
]