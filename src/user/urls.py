from django.urls import path, include
from user.views import AdminViewSet, ReceptionViewSet, DoctorViewSet, PatientViewSet, TokenObtainPairFormView, TokenRefreshFormView, SendOTPView, VerifyOTPView
from django.contrib.auth import views as auth_views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'admins', AdminViewSet, basename='admin')
router.register(r'receptions', ReceptionViewSet, basename='reception')
router.register(r'doctors', DoctorViewSet, basename='doctor')
router.register(r'patients', PatientViewSet, basename='patient')

urlpatterns = [
    path('api/', include(router.urls)),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('token/', TokenObtainPairFormView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshFormView.as_view(), name='token_refresh'),
    path('otp/send/', SendOTPView.as_view(), name='send_otp'),
    path('otp/verify/', VerifyOTPView.as_view(), name='verify_otp'),

]