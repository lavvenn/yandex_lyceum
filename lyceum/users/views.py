__all__ = ()

from datetime import timedelta

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from users.forms import ProfileForm, SingUpForm, UserForm
from users.models import User


def register(request):
    if request.method == 'POST':
        form = SingUpForm(request.POST or None)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_active = settings.DEFAULT_USER_IS_ACTIVE
            user.save()
            messages.success(
                request,
                'Профиль успешно создан, можете войти в него.',
            )
            return redirect('users:login')

    else:
        form = SingUpForm()

    return render(request, 'users/signup.html', {'form': form})


def activate_user(request, username):
    user = get_object_or_404(User, username=username)
    now = timezone.now()

    if not user.is_active and (now - user.date_joined) <= timedelta(hours=12):
        user.is_active = True
        user.save()
        message = 'Ваш аккаунт успешно активирован.'
    else:
        message = 'Срок активации истёк или пользователь уже активен.'

    return render(
        request,
        'users/activation_result.html',
        {'message': message},
    )


def activate_user_after_fail_attempts(request, username):
    user = get_object_or_404(User, username=username)
    now = timezone.now()

    if not user.is_active and (now - user.profile.last_attempt) <= timedelta(
        hours=168,
    ):
        user.is_active = True
        user.save()
        message = 'Ваш аккаунт успешно активирован.'
    else:
        message = 'Срок активации истёк или пользователь уже активен.'

    return render(
        request,
        'users/activation_result.html',
        {'message': message},
    )


def users_list(request):
    users = User.objects.active()
    return render(request, 'users/user_list.html', {'users': users})


def user_detail(request, pk):
    user = get_object_or_404(User, pk=pk)
    return render(request, 'users/user_detail.html', {'user': user})


@login_required
def profile(request):
    if request.method == 'POST':
        user_form = UserForm(request.POST, instance=request.user)
        profile_form = ProfileForm(
            request.POST,
            request.FILES,
            instance=request.user.profile,
        )

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Профиль успешно обновлен.')
            return redirect('users:profile')
    else:
        user_form = UserForm(instance=request.user)
        profile_form = ProfileForm(instance=request.user.profile)

    return render(
        request,
        'users/profile.html',
        {
            'user_form': user_form,
            'profile_form': profile_form,
        },
    )
