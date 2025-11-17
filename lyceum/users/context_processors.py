__all__ = []

from django.contrib.auth import get_user_model
from django.utils import timezone

User = get_user_model()


def birthday_context(request):
    try:
        current_date = timezone.now().date()

        birthday_users = (
            User.objects.filter(
                is_active=True,
                profile__birthday__isnull=False,
                profile__birthday__month=current_date.month,
                profile__birthday__day=current_date.day,
            )
            .select_related('profile')
            .values('first_name', 'last_name', 'email', 'profile__birthday')
        )

        formatted_users = []
        for user in birthday_users:
            formatted_users.append(
                {
                    'first_name': user['first_name'],
                    'last_name': user['last_name'],
                    'email': user['email'],
                    'birthday': user['profile__birthday'],
                },
            )

        return {
            'birthday_users': formatted_users,
            'current_date': current_date,
        }

    except Exception:
        return {'birthday_users': []}
