from django import forms
from django.contrib.auth.models import User

from .models import Group, Member


class GroupForm(forms.ModelForm):
    class Meta:
        model = Group
        fields = ['name']

class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = ['name', 'email', 'wishlist']

class UserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput())
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ['email', 'password']