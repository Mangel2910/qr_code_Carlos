from django.urls import path

from . import views
app_name = "Personal_app"
urlpatterns = [
    path('qr_form/', views.FormUsuarioView.as_view()),
    path('qr/', views.qr_Usuario, name='qr_code')
]
