__all__ = ()

from datetime import timedelta

from django.contrib.auth.decorators import login_required
from django.db import models
from django.shortcuts import redirect
from django.utils import timezone
from django.utils.decorators import method_decorator
from django.views.generic import DetailView, ListView

from catalog.models import Item
from rating.forms import RatingForm
from rating.models import Rating

NUMBER_OF_FRIDAY_ITEMS = 5


class NewItemsView(ListView):
    model = Item
    template_name = 'catalog/item_list.html'
    context_object_name = 'items'

    base_qs = Item.objects.published_with_all_related()

    queryset = base_qs.filter(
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

    base_qs = Item.objects.published_with_all_related()

    queryset = base_qs.filter(updated_at__week_day=6).order_by(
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

    base_qs = Item.objects.published_with_all_related()

    queryset = base_qs.annotate(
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

    def get_queryset(self):
        return (
            super()
            .get_queryset()
            .filter(
                is_published=True,
                category__is_published=True,
            )
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        item = self.object
        ratings_stats = item.ratings.aggregate(
            avg=models.Avg('value'),
            count=models.Count('id'),
            max=models.Max('value'),
            min=models.Min('value'),
        )
        if ratings_stats['count'] and ratings_stats['count'] > 0:
            max_user = (
                Rating.objects.select_related('user')
                .filter(item=item, value=ratings_stats['max'])
                .latest('created_at')
            )

            min_user = (
                Rating.objects.select_related('user')
                .filter(item=item, value=ratings_stats['min'])
                .latest('created_at')
            )
        else:
            max_user = None
            min_user = None

        user = self.request.user
        if user.is_authenticated:
            user_rating = Rating.objects.filter(item=item, user=user).first()
            rating_form = RatingForm(instance=user_rating)
        else:
            user_rating = None
            rating_form = None

        context.update(
            {
                'avg_rating': ratings_stats['avg'],
                'ratings_count': ratings_stats['count'],
                'user_rating': user_rating,
                'rating_form': rating_form,
                'max_user': max_user,
                'min_user': min_user,
            },
        )
        return context

    @method_decorator(login_required)
    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        user = request.user

        user_rating = Rating.objects.filter(
            item=self.object,
            user=user,
        ).first()
        rating_form = RatingForm(request.POST, instance=user_rating)
        if rating_form.is_valid():
            rating = rating_form.save(commit=False)
            rating.user = user
            rating.item = self.object
            rating.save()
            return redirect('catalog:item', pk=self.object.pk)

        context = self.get_context_data()
        context['rating_form'] = rating_form
        return self.render_to_response(context)
