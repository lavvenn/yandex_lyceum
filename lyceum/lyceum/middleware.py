import re

from django.conf import settings


def reverse_russian_words_in_text(text):
    russian_word_pattern = re.compile(r'([а-яА-ЯёЁ]+)', re.UNICODE)

    def reverse_match(match):
        return match.group(0)[::-1]

    return russian_word_pattern.sub(reverse_match, text)


class ReverseEatch10RuWordsMiddleware:
    counter = 0

    def __init__(self, get_response):
        self.get_response = get_response
        self.is_enabled = getattr(settings, 'ALLOW_REVERSE', True)

    def __call__(self, request):
        response = self.get_response(request)

        if not self.is_enabled:
            return response

        ReverseEatch10RuWordsMiddleware.counter += 1

        if ReverseEatch10RuWordsMiddleware.counter % 10 == 0:
            content_type = response.get('Content-Type', '').lower()
            if content_type.startswith('text/') or content_type == '':
                try:
                    content = response.content.decode(response.charset)
                except Exception:
                    return response

                content = reverse_russian_words_in_text(content)
                response.content = content.encode(response.charset)
                response['Content-Length'] = str(len(response.content))

        return response
