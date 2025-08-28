from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

# This form lets people register a new account
class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)  # we ask for email too

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
