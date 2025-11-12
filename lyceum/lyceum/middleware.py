__all__ = ()

import re

from django.conf import settings

from users.models import User


class ReverseEatch10RuWordsMiddleware:
    requests_counter = 0

    def __init__(self, get_response):
        self.get_response = get_response
        self.russian_re = re.compile(r'\b[а-яА-ЯЁё]+\b', re.UNICODE)

    def __call__(self, request):
        if not settings.ALLOW_REVERSE:
            return self.get_response(request)

        ReverseEatch10RuWordsMiddleware.requests_counter += 1
        counter = ReverseEatch10RuWordsMiddleware.requests_counter
        response = self.get_response(request)
        if counter % 10 == 0:
            content = response.content.decode(response.charset)
            result = self.russian_re.sub(lambda m: m.group(0)[::-1], content)
            response.content = result.encode(response.charset)

        return response


class UserProxyMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if hasattr(request, 'user') and request.user.is_authenticated:
            user_id = request.user.id
            request.user = User.objects.get(id=user_id)

        return self.get_response(request)
