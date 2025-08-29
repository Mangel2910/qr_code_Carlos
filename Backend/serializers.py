from .models import UsaurioInicioSesion
from rest_framework import serializers


class UsuarioSerializers(serializers.ModelSerializer):
    class Meta:
        model = UsaurioInicioSesion
        fields = ('__all__')