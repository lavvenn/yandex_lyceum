import re

from django.core.exceptions import ValidationError
from django.utils.deconstruct import deconstructible


@deconstructible
class ValidateMustContain:
    def __init__(self, *required_words):
        self.required_words = required_words

    def __call__(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValidationError('Текст обязателен')
        text = value.lower()
        text = re.sub(r'[^a-zA-Zа-яА-ЯёЁ\s]', ' ', text)
        words = text.split()
        if not words:
            raise ValidationError('Текст не содержит слов')
        if not any(word == w for word in words for w in self.required_words):
            raise ValidationError(
                'Обязательно содержится слово:'
                f'{", ".join(self.required_words)}',
            )


def luxurious_excellent_validator(value):
    must_be_words = ['роскошно', 'превосходно']
    text = value.lower()
    text = re.sub(
        r'[^a-zA-Zа-яА-ЯёЁ\s]',
        ' ',
        text,
    )  # удалить всё, кроме русских букв и пробелов
    words = text.split()
    if not words:
        raise ValidationError('Текст не содержит слов')
    if not any(word in must_be_words for word in words):
        raise ValidationError(
            'Обязательно содержится слово превосходно или роскошно',
        )
    return str(value)


__all__ = ['ValidateMustContain']
