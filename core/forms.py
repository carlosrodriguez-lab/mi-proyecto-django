from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Tarea

class TareaForm(forms.ModelForm):
    class Meta:
        model = Tarea
        fields = ['titulo', 'categoria']
        widgets = {
            'titulo': forms.TextInput(attrs={
                'placeholder': 'Escribe una nueva tarea...',
                'class': 'form-control me-2'
            }),
            'categoria': forms.Select(attrs={
                'class': 'form-select me-2'
            })
        }

class RegistroForm(UserCreationForm):
    email = forms.EmailField(
        required=False,
        widget=forms.EmailInput(attrs={'class': 'form-control'})
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.setdefault('class', 'form-control')