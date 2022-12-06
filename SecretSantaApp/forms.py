from django import forms
from .models import Group, Member

class GroupForm(forms.ModelForm):
    class Meta:
        model = Group
        fields = ['name']

class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = ['name', 'email', 'wishlist']