__all__ = ()

from rest_framework import viewsets

from api import serializers
from catalog.models import Item


class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.published_with_all_related()
    serializer_class = serializers.ItemSerializer
