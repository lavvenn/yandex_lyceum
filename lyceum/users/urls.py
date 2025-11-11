from django.conf import settings
from django.contrib.auth import views
from django.urls import path

import users.forms
import users.views

app_name = 'users'

urlpatterns = [
    path(
        'login/',
        views.LoginView.as_view(
            template_name='users/login.html',
            form_class=users.forms.LoginForm,
        ),
        name='login',
    ),
    path(
        'logout/',
        views.LogoutView.as_view(template_name='users/logout.html'),
        name='logout',
    ),
    path(
        'password_change/',
        views.PasswordChangeView.as_view(
            template_name='users/change_password.html',
            form_class=users.forms.ChangePasswordForm,
        ),
        name='change_password',
    ),
    path(
        'password_change/done/',
        views.PasswordChangeDoneView.as_view(
            template_name='users/change_password_done.html',
        ),
        name='change_password_done',
    ),
    path(
        'password_reset/',
        views.PasswordResetView.as_view(
            template_name='users/password_reset.html',
            from_email=settings.MAIL,
            html_email_template_name='users/password_reset_email.html',
        ),
        name='password_reset',
    ),
    path(
        'password_reset/done/',
        views.PasswordResetDoneView.as_view(
            template_name='users/password_reset_done.html',
        ),
        name='password_reset_done',
    ),
    path(
        'password_reset/<uidb64>/<token>/',
        views.PasswordResetConfirmView.as_view(
            template_name='users/password_reset_confirm.html',
        ),
        name='password_reset_confirm',
    ),
    path(
        'password_reset/complete/',
        views.PasswordResetCompleteView.as_view(
            template_name='users/password_reset_complete.html',
        ),
        name='password_reset_complete',
    ),
    path(
        'signup/',
        users.views.register,
        name='signup',
    ),
    path(
        'activate/<str:username>/',
        users.views.activate_user,
        name='activate_user',
    ),
    path(
        'users_list/',
        users.views.users_list,
        name='lists_users',
    ),
    path('user/<int:pk>/', users.views.user_detail, name='user-detail'),
    path('profile/', users.views.profile, name='profile'),
]
