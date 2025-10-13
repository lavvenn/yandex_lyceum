from string import punctuation

from django.core.exceptions import ValidationError


def luxurious_excellent_validator(value):
    must_be_words = ['роскошно', 'превосходно']
    text = value.lower()
    for p in punctuation:
        text = text.replace(p, ' ')
    words = text.split()
    if not any(word == w for w in words for word in must_be_words):
        raise ValidationError(
            'Обязательно содержится слово превосходно или роскошно',
        )
    return str(value)
