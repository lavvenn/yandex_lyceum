__all__ = ()

from datetime import timedelta

from django.conf import settings
from django.contrib.auth.backends import BaseBackend
from django.utils import timezone

from users.models import User


class EmailAuthBackend(BaseBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        if not username or not password:
            return None

        normalized_email = User.objects.normalize_email(username)

        try:
            user = User.objects.get(email=normalized_email)
        except User.DoesNotExist:
            try:
                user = User.objects.get(username=username)
            except User.DoesNotExist:
                return None

        profile = user.profile

        # Проверка блокировки
        if not user.is_active:
            # Проверка срока действия блока (168 часов = 7 дней)
            if (
                profile.last_attempt
                and timezone.now() - profile.last_attempt
                <= timedelta(hours=168)
            ):
                return None
            # Авторизовать не блокированного через Активировать отдельно
            user.is_active = True
            profile.attempts_count = 0
            profile.last_attempt = None
            user.save()
            profile.save()

        if user.check_password(password):
            # Сброс счетчика при успешном входе
            profile.attempts_count = 0
            profile.last_attempt = None
            user.save()
            profile.save()
            return user
        # Увеличиваем счетчик и обновляем время попытки
        profile.attempts_count += 1
        profile.last_attempt = timezone.now()
        if profile.attempts_count >= settings.MAX_AUTH_ATTEMPTS:
            user.is_active = False
            # Можно здесь триггерить отправку письма с активацией
        user.save()
        profile.save()
        return None

    def get_user(self, user_id):
        try:
            return User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None
