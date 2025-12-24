# app_name/forms.py
from django import forms

class UsernameForm(forms.Form):
    username = forms.CharField(
        label='Nombre de Usuario a Buscar',
        max_length=100,
        widget=forms.TextInput(attrs={'placeholder': 'Ej. johndoe'})
    )