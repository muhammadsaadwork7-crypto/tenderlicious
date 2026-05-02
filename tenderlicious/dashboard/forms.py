from django import forms
from django.contrib.auth import get_user_model
from menu.models import MenuItem

User = get_user_model()


class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = [
            'username', 'email', 'first_name', 'last_name', 'phone',
            'role', 'is_verified', 'address', 'profile_picture'
        ]


class MenuItemForm(forms.ModelForm):
    class Meta:
        model = MenuItem
        fields = [
            'category', 'name', 'description', 'price', 'item_type',
            'image', 'is_available', 'preparation_time'
        ]
