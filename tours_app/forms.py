from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Comentario, Reserva, Tour


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, label="Correo electronico")

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")


class TourForm(forms.ModelForm):
    class Meta:
        model = Tour
        fields = (
            "nombre",
            "descripcion",
            "imagen",
            "precio",
            "ubicacion",
            "categoria",
            "duracion_dias",
            "cupos",
            "calificacion",
        )
        widgets = {
            "descripcion": forms.Textarea(attrs={"rows": 5}),
        }


class ReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ("fecha", "cantidad")
        widgets = {
            "fecha": forms.DateInput(attrs={"type": "date"}),
            "cantidad": forms.NumberInput(attrs={"min": 1}),
        }


class ComentarioForm(forms.ModelForm):
    class Meta:
        model = Comentario
        fields = ("contenido",)
        widgets = {
            "contenido": forms.Textarea(attrs={"rows": 3, "placeholder": "Comparte tu experiencia"}),
        }
