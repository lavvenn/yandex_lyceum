__all__ = ()

from rest_framework import serializers

from catalog.models import Item


class ItemSerializer(serializers.ModelSerializer):
    tags = serializers.StringRelatedField(many=True)
    category = serializers.StringRelatedField()
    main_image = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Item
        fields = (
            Item.name.field.name,
            Item.text.field.name,
            Item.tags.field.name,
            Item.category.field.name,
            Item.main_image.field.name,
        )
