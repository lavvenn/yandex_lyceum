from django.db import models


class BaseModel(models.Model):

    name = models.TextField('название', max_length=150)
    is_published = models.BooleanField('опубликовано', default=True)

    class Meta:
        abstract = True
