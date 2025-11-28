from django.urls import path
from .views import RegisterView, VerifyCodeView, PatientCreateView, listar_usuarios, eliminar_usuario
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path("register/", RegisterView.as_view()),
    path("verify-code/", VerifyCodeView.as_view()),
    path("token/", TokenObtainPairView.as_view()),
    path("token/refresh/", TokenRefreshView.as_view()),
    path("patients/", PatientCreateView.as_view()),
    
    path("usuarios/", listar_usuarios, name='listar-usuarios'),
    path("usuarios/<int:user_id>/", eliminar_usuario, name='eliminar-usuario'),
]
