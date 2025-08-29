from django.contrib import admin
from .models import UsaurioInicioSesion
# Register your models here.


class FormUsuarioAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'Nombres',
        'Apellidos',
        'Correo',
        'Ficha',
        'Contraseña',
        'qr_code',
    )
    list_filter = ('Nombres', 'Correo')


admin.site.register(UsaurioInicioSesion, FormUsuarioAdmin)