
from django.shortcuts import render
from django.urls import reverse_lazy
from .models import UsaurioInicioSesion
from rest_framework import generics
from django.views.generic import CreateView

# Create your views here.
from .form import FormUsuarioView

# cramos la clase del formulario 
class FormUsuarioView(CreateView):
    template_name = 'Formulario/form.html'
    model = UsaurioInicioSesion
    # Podemos cambiar (fields), ya que esta se encuentra en la clase del archivo form.py.
    form_class = FormUsuarioView
    success_url = reverse_lazy('Personal_app:qr_code')

def qr_Usuario(request):
    obj = UsaurioInicioSesion.objects.all()
    return render(request, 'QR/QR_welcome.html' ,{'obj': obj})
    

