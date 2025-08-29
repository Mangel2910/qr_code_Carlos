from django import forms

# Importamos el modelo Personal
from .models import UsaurioInicioSesion


# Creamos la clase del formulario usando como parametros form y modelForm
class FormUsuarioView(forms.ModelForm):
    #Creamos una clase meta
    class Meta:
        model = UsaurioInicioSesion
        # Llamamos al los campos que queremos visualizar
        fields = (
            'id',
            'Nombres',
            'Apellidos',
            'Correo',
            'Ficha',
            'Contraseña',
            'qr_code',
        )

        # Aqui podemos agregarles estilos a los inputs cuando usamos el ({{ form }}) en el html
        widgets = {
            # Nombramoa el campo al cual queremos que haga el diseño y llamamos su etiqueta
            'Nombres': forms.TextInput(
                # (attrs) significa atribitos 
                attrs= {
                    # El diseño que vamos a colocar y el mensaje
                    'placeholder': 'Ingrese su nombre'
                }
            ),
            'Correo': forms.TextInput(
                attrs= {
                    'placeholder': 'Dijite un correo valido'
                }
            )
        }


