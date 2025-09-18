
from django import forms


class MemberForm(forms.Form):
    userId=forms.CharField(max_length=64,label='userId')
    password=forms.CharField(max_length=64,label='password',widget=forms.PasswordInput())
    