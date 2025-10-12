from django.core import validators


def luxurious_excellent_validator(value):
    must_be_word = ['роскошно', 'превосходно']
    if not any(element in must_be_word for element in value.split(' ')):
        raise validators.ValidationError(
            'Обязательно содержится слово превосходно или роскошно'
        )
    return value
