import re

from django.conf import settings


class ReverseEatch10RuWordsMiddleware:

    requests_counter = 0

    def __init__(self, get_response):

        self.get_response = get_response
        self.russian_word_re = re.compile(r'([а-яА-ЯёЁ]+)', re.UNICODE)

    def __call__(self, request):
        if not getattr(settings, 'ALLOW_REVERSE', True):
            return self.get_response(request)
        ReverseEatch10RuWordsMiddleware.requests_counter += 1
        counter = ReverseEatch10RuWordsMiddleware.requests_counter

        response = self.get_response(request)
        content_type = response.get('Content-Type', '').lower()
        is_text = content_type.startswith('text/') or content_type == ''

        if counter % 10 == 0 and is_text:
            content = response.content.decode(response.charset)
            result = self.russian_word_re.sub(
                lambda m: m.group(0)[::-1], content)
            response.content = result.encode(response.charset)
            response['Content-Length'] = str(len(response.content))

        return response
