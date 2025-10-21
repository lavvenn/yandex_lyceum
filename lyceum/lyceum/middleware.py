import re

from django.conf import settings


class ReverseEatch10RuWordsMiddleware:

    requests_counter = 0

    def __init__(self, get_response):

        self.get_response = get_response
        self.russian_re = re.compile(r'([а-яА-ЯёЁ]+)', re.UNICODE)

    def __call__(self, request):

        if not settings.ALLOW_REVERSE:
            return self.get_response(request)
        ReverseEatch10RuWordsMiddleware.requests_counter += 1
        counter = ReverseEatch10RuWordsMiddleware.requests_counter

        response = self.get_response(request)
        if counter % 10 == 0 and (
            request.path.startswith('/ru/coffee/')
            or request.path.startswith('/en/coffee/')
            or request.path.startswith('/coffee/')
        ):
            content = response.content.decode(response.charset)
            result = self.russian_re.sub(lambda m: m.group(0)[::-1], content)
            response.content = result.encode(response.charset)

        return response


__all__ = ['ReverseEatch10RuWordsMiddleware']
