import re

from django.conf import settings


def reverse_russian_words_in_html(html_text):
    russian_word_re = re.compile(r'([а-яА-ЯёЁ]+)', re.UNICODE)
    parts = re.split(r'(<[^>]+>)', html_text)

    def rev(m):
        return m.group(0)[::-1]

    for i in range(len(parts)):
        if i % 2 == 0:
            parts[i] = russian_word_re.sub(rev, parts[i])
    return ''.join(parts)


class ReverseRussianWordsMiddleware:
    counter = 0

    def __init__(self, get_response):
        self.get_response = get_response
        self.allow_reverse = getattr(settings, 'ALLOW_REVERSE', True)

    def __call__(self, request):
        response = self.get_response(request)

        if not self.allow_reverse:
            return response

        ReverseRussianWordsMiddleware.counter += 1

        if ReverseRussianWordsMiddleware.counter % 10 == 0:
            content_type = response.get('Content-Type', '').lower()
            if content_type.startswith('text/') or content_type == '':
                try:
                    content = response.content.decode(response.charset)
                except Exception:
                    return response
                content = reverse_russian_words_in_html(content)
                response.content = content.encode(response.charset)
                response['Content-Length'] = str(len(response.content))
        return response
