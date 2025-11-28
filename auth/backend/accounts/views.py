from rest_framework import generics, status, permissions
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from django.conf import settings
from .models import VerificationCode, Patient
from .serializers import RegisterSerializer, VerifyCodeSerializer, PatientSerializer, UsuarioListSerializer, UsuarioEliminarSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.decorators import api_view, permission_classes
from .permissions import IsAdminUser

User = get_user_model()


# Envío de correo con el código
def send_verification_email(user, code):
    subject = "Verificación de cuenta - GenoSentinel"
    message = f"Hola {user.first_name}, tu código de verificación es {code}. Expira en 5 minutos."
    send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [user.email])


def generate_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)
    return {"refresh": str(refresh), "access": str(refresh.access_token)}


# ------------------------------
# Registro de usuario
# ------------------------------
class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

    def perform_create(self, serializer):
        user = serializer.save()  # se encarga de validar y crear el usuario
        code_obj = VerificationCode.generate_code(user)
        send_verification_email(user, code_obj.code)
        return user

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(
            {"detail": "Te enviamos un correo con el código de verificación. Revisa tu bandeja de entrada."},
            status=status.HTTP_201_CREATED
        )

# ------------------------------
# Verificación de código
# ------------------------------
class VerifyCodeView(generics.GenericAPIView):
    serializer_class = VerifyCodeSerializer
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data["email"]
        code = serializer.validated_data["code"]

        try:
            user = User.objects.get(email=email)
            code_obj = VerificationCode.objects.filter(user=user).latest("created_at")
        except (User.DoesNotExist, VerificationCode.DoesNotExist):
            return Response({"detail": "Código o usuario inválido."}, status=400)

        if not code_obj.is_valid() or code_obj.code != code:
            return Response({"detail": "Código inválido o expirado."}, status=400)

        code_obj.used = True
        code_obj.save()

        user.is_active = True
        user.is_verified = True
        user.save()

        return Response({"detail": "Cuenta verificada correctamente."})


# ------------------------------
# Crear Paciente (solo ADMIN)
# ------------------------------
class PatientCreateView(generics.CreateAPIView):
    serializer_class = PatientSerializer
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *args, **kwargs):
        if request.user.role != "ADMIN":
            return Response({"detail": "Solo un administrador puede crear pacientes."}, status=403)

        user_data = {
            "first_name": request.data.get("first_name"),
            "last_name": request.data.get("last_name"),
            "email": request.data.get("email"),
            "password": request.data.get("password", "123456"),
            "role": "PATIENT",
        }

        user = User.objects.create_user(**user_data)
        patient = Patient.objects.create(
            user=user,
            dni=request.data.get("dni"),
            birth_date=request.data.get("birth_date"),
            phone=request.data.get("phone"),
            address=request.data.get("address"),
        )

        return Response(PatientSerializer(patient).data, status=201)
    
    
    
@api_view(['GET'])
@permission_classes([IsAdminUser])
def listar_usuarios(request):
    usuarios = User.objects.all().order_by('-date_joined')
    serializer = UsuarioListSerializer(usuarios, many=True)
    return Response(serializer.data)


@api_view(['DELETE'])
@permission_classes([IsAdminUser])
def eliminar_usuario(request, user_id):
    try:
        usuario = User.objects.get(id=user_id)
        usuario.delete()
        return Response({'message': 'Usuario eliminado correctamente.'}, status=200)
    except User.DoesNotExist:
        return Response({'error': 'Usuario no encontrado.'}, status=404)