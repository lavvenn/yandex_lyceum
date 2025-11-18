__all__ = ()

from django.utils import timezone
from django.utils.deprecation import MiddlewareMixin
import pytz
import requests

from users.models import User


class UserProxyMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if hasattr(request, 'user') and request.user.is_authenticated:
            user_id = request.user.id
            request.user = User.objects.get(id=user_id)

        return self.get_response(request)


class TimezoneMiddleware(MiddlewareMixin):
    def process_request(self, request):
        tzname = None
        tzname = self.get_timezone_from_ip(request)

        if tzname:
            try:
                timezone.activate(pytz.timezone(tzname))
                request.user_timezone = tzname
            except pytz.UnknownTimeZoneError:
                self.use_server_timezone(request)
        else:
            self.use_server_timezone(request)

    def get_timezone_from_ip(self, request):
        try:
            x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
            if x_forwarded_for:
                ip = x_forwarded_for.split(',')[0]
            else:
                ip = request.META.get('REMOTE_ADDR')

            if (
                ip in ['127.0.0.1', 'localhost']
                or ip.startswith('192.168.')
                or ip.startswith('10.')
            ):
                return None

            try:
                response = requests.get(
                    f'http://ipapi.co/{ip}/timezone/',
                    timeout=2,
                )
                if response.status_code == 200:
                    return response.text.strip()
            except Exception:
                pass

        except Exception:
            pass

        return None

    def use_server_timezone(self, request):
        timezone.deactivate()
        request.user_timezone = None
