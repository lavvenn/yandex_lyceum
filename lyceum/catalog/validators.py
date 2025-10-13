from string import punctuation

from django.core import validators


def luxurious_excellent_validator(value):
    must_be_roots = ['роскошн', 'превосходн']

    text = value.lower()
    for p in punctuation:
        text = text.replace(p, ' ')

    words = text.split()

    for word in words:
        for root in must_be_roots:
            if word.startswith(root):
                return value

    raise validators.ValidationError(
        'Обязательно содержится слово превосходно или роскошно',
    )
