__all__ = ()

from django import forms
from django.contrib.auth.forms import (
    AuthenticationForm,
    PasswordChangeForm,
    UserChangeForm,
    UserCreationForm,
)
from django.contrib.auth.models import User
from django.db.models import Q

from users.models import Profile


class SingUpForm(UserCreationForm):

    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.visible_fields():
            field.field.widget.attrs.update({'class': 'form-control'})

    def clean_password2(self):
        cleaned_data = self.cleaned_data
        if cleaned_data['password1'] != cleaned_data['password2']:
            raise forms.ValidationError('Пароли не совпадают')

        return cleaned_data['password1']


class UserForm(UserChangeForm):
    password = None

    class Meta(UserChangeForm.Meta):
        model = User
        fields = ['email', 'first_name']
        exclude = ['password']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.visible_fields():
            field.field.widget.attrs.update({'class': 'form-control'})

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError(
                'Пользователь с таким email уже существует',
            )

        return email


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = [
            Profile.birthday.field.name,
            Profile.image.field.name,
            Profile.coffee_count.field.name,
        ]

        widgets = {
            Profile.birthday.field.name: forms.DateInput(
                format='%Y-%m-%d',
                attrs={'type': 'date'},
            ),
            Profile.coffee_count.field.name: forms.NumberInput(
                attrs={'readonly': True, 'disabled': 'disabled'},
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.visible_fields():
            field.field.widget.attrs.update({'class': 'form-control'})

        self.fields[Profile.coffee_count.field.name].required = False


class LoginForm(AuthenticationForm):
    username = forms.CharField(label='Email или имя пользователя')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Добавляем class="form-control" всем полям
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})

    def clean(self):
        username = self.cleaned_data.get('username')
        password = self.cleaned_data.get('password')

        if username and password:
            # Поиск пользователя по username или email
            user_qs = User.objects.filter(
                Q(username=username) | Q(email=username),
            )
            if not user_qs.exists():
                raise forms.ValidationError('Пользователь не найден')

            user = user_qs.first()
            if not user.check_password(password):
                raise forms.ValidationError('Неверный пароль')

            if not user.is_active:
                raise forms.ValidationError('Пользователь не активен')

            self.user_cache = user

        return self.cleaned_data


class ChangePasswordForm(PasswordChangeForm):
    class Meta:
        model = User
        fields = ['old_password', 'new_password1', 'new_password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.visible_fields():
            field.field.widget.attrs.update({'class': 'form-control'})
