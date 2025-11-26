__all__ = []

from django.contrib.auth import get_user_model
from django.utils import timezone
from django.db.models import Q
import calendar

User = get_user_model()


def birthday_context(request):
    try:
        current_date = timezone.now().date()
        current_month = current_date.month
        current_day = current_date.day
        current_year = current_date.year
        
        is_leap_year = calendar.isleap(current_year)

        birthday_query = Q(
            is_active=True,
            profile__birthday__isnull=False,
            profile__birthday__month=current_month,
            profile__birthday__day=current_day,
        )
        
        if current_month == 2 and current_day == 28 and not is_leap_year:
            birthday_query |= Q(
                is_active=True,
                profile__birthday__isnull=False,
                profile__birthday__month=2,
                profile__birthday__day=29,
            )

        birthday_users = (
            User.objects.filter(birthday_query)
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