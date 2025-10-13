from string import punctuation

from django.core import validators


def luxurious_excellent_validator(value):
    must_be_word = ['роскошно', 'превосходно']
    cleen_value = value.lower().translate(str.maketrans('', '', punctuation))

    all_clean_value_words = cleen_value.split()

    if not any(word in all_clean_value_words for word in must_be_word):
        raise validators.ValidationError(
            'Обязательно содержится слово превосходно или роскошно',
        )
    return value
