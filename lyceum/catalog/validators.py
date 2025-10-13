from string import punctuation

from django.core import validators


def luxurious_excellent_validator(value):
    must_be_words = ['роскошно', 'превосходно']

    text = value.lower()

    for p in punctuation:
        text = text.replace(p, ' ')

    words = text.split()

    if any(word in words for word in must_be_words):
        print(f'{value} +++++++++++++++++++++++++++')
        return value
    print(f'{value} +++++++++++++++++++++++++++')
    raise validators.ValidationError(
        'Обязательно содержится слово превосходно или роскошно',
    )
