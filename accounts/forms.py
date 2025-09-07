from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Business, Branch

class BusinessRegistrationForm(forms.ModelForm):
    branches = forms.CharField(required=False, help_text="Comma-separated branch names", label="Branches (optional)")
    create_admin = forms.BooleanField(required=False, initial=False, label="Create admin user for this business")
    admin_username = forms.CharField(required=False)
    admin_password = forms.CharField(required=False, widget=forms.PasswordInput)
    admin_email = forms.EmailField(required=False)

    class Meta:
        model = Business
        fields = ("name","address","location")

class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)
