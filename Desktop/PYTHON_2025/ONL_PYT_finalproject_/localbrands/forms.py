from django import forms
from .models import LocalBrands
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm


class LocalBrandForm(forms.ModelForm):
    """Form to create a new local brand."""
    class Meta:
        model = LocalBrands
        fields = ['name', 'origin', 'category', 'gender', 'fabric', 'website']

class BrandEditForm(forms.ModelForm):
    """Form to edit an existing local brand."""
    class Meta:
        model = LocalBrands
        fields = ['name', 'description', 'website', 'origin', 'gender', 'category', 'fabric']
        widgets = {
            'gender': forms.CheckboxSelectMultiple,
            'category': forms.CheckboxSelectMultiple,
            'fabric': forms.CheckboxSelectMultiple,
        }
class UserRegisterForm(UserCreationForm):
    """Form to register a new user with optional email."""
    email = forms.EmailField(required=True)  # optional, but useful
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']