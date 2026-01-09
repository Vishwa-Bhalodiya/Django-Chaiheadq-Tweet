from django import forms
from .models import Tweet
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm


class TweetForm(forms.ModelForm):
    class Meta:
        model= Tweet
        fields = ['text', 'photo']
        
BASE_INPUT_CLASS = "form-control bg-dark text-light border-secondary rounded-pill py-2"
class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField()
    class Meta:
        model = User
        fields=('username', 'email', 'password1', 'password2')
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({
                "class": BASE_INPUT_CLASS,
                "placeholder": field.label
        })
        field.help_text = ""


class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({
                "class": BASE_INPUT_CLASS,
                "placeholder": field.label
            })
            field.help_text= ""
