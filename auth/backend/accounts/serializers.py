from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import VerificationCode, Patient

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["first_name", "last_name", "email", "password"]
        extra_kwargs = {"password": {"write_only": True}}

    def create(self, validated_data):
        password = validated_data.pop("password")
        user = User.objects.create(**validated_data)
        user.set_password(password)
        user.is_active = False
        user.role = "ADMIN"
        user.save()
        return user


class VerifyCodeSerializer(serializers.Serializer):
    email = serializers.EmailField()
    code = serializers.CharField(max_length=6)


class PatientSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(source="user.email", read_only=True)
    first_name = serializers.CharField(source="user.first_name", read_only=True)
    last_name = serializers.CharField(source="user.last_name", read_only=True)

    class Meta:
        model = Patient
        fields = ["id", "email", "first_name", "last_name", "dni", "birth_date", "phone", "address"]


#listar usuarios
class UsuarioListSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'first_name', 'last_name', 'email', 'role', 'is_active', 'date_joined']
        read_only_fields = ['id', 'date_joined']


#eliminar usuario
class UsuarioEliminarSerializer(serializers.Serializer):
    message = serializers.CharField(read_only=True)