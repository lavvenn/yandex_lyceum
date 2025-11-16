__all__ = ()

from datetime import timedelta

from django.db import models
from django.utils import timezone
from django.views.generic import DetailView, ListView

from catalog.models import Images, Item

NUMBER_OF_FRIDAY_ITEMS = 5


class NewItemsView(ListView):
    model = Item
    template_name = 'catalog/item_list.html'
    context_object_name = 'items'

    queryset = Item.objects.filter(
        created_at__gte=timezone.now() - timedelta(days=7),
    ).order_by('?')[:5]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Новинки'
        return context


class FridayItemsView(ListView):
    model = Item
    template_name = 'catalog/item_list.html'
    context_object_name = 'items'

    queryset = Item.objects.filter(updated_at__week_day=6).order_by(
        '-updated_at',
    )[:NUMBER_OF_FRIDAY_ITEMS]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Пятница'
        return context


class UnverifiedItemsView(ListView):
    model = Item
    template_name = 'catalog/item_list.html'
    context_object_name = 'items'

    queryset = Item.objects.annotate(
            created_sec=models.functions.TruncSecond('created_at'),
            updated_sec=models.functions.TruncSecond('updated_at'),
        ).filter(created_sec=models.F('updated_sec'))

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Непроверенное'
        return context


class ItemListView(ListView):
    template_name = 'catalog/item_list_categories.html'
    context_object_name = 'items'

    queryset = Item.objects.published_with_all_related()


class ItemDetailView(DetailView):
    model = Item
    template_name = 'catalog/item.html'
    context_object_name = 'item'

    queryset = Item.objects.item_detail()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['images'] = Images.objects.filter(item_id=self.object.pk)
        return context
