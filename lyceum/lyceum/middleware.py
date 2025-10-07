import re

from django.conf import settings


class ReverseRussianWordsMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.counter = 0
        self.allow_reverse = getattr(settings, 'ALLOW_REVERSE', True)
        self.russian_word_re = re.compile(r'([а-яА-ЯёЁ]+)', re.UNICODE)

    def __call__(self, request):
        response = self.get_response(request)
        if not self.allow_reverse:
            return response
        self.counter += 1

        content_type = response.get('Content-Type', '').lower()
        if self.counter % 10 == 0 and (
            content_type.startswith('text/') or content_type == ''
        ):
            try:
                content = response.content.decode(response.charset)
            except Exception:
                return response

            content = self.russian_word_re.sub(self.reverse_word, content)
            response.content = content.encode(response.charset)
            response['Content-Length'] = str(len(response.content))

        return response

    def reverse_word(self, match):
        word = match.group(0)
        return word[::-1]
