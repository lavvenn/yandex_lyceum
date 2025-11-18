__all__ = []
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import models
from django.shortcuts import get_object_or_404, redirect
from django.utils.decorators import method_decorator
from django.views.decorators.http import require_http_methods
from django.views.generic import DetailView, ListView

from catalog.models import Item, Tag
from rating.forms import RatingForm
from rating.models import Rating
from users.models import User


class ItemDetailView(DetailView):
    template_name = 'catalog/item.html'
    context_object_name = 'item'

    def setup(self, request, *args, **kwargs):
        super().setup(request, *args, **kwargs)
        self.user = get_object_or_404(User, username=kwargs['name'])
        self.maximum = kwargs.get('maximum', False)

    def get_object(self):
        if self.maximum:
            result_value = Rating.objects.filter(user=self.user).aggregate(
                max_val=models.Max('value'),
            )['max_val']
        else:
            result_value = Rating.objects.filter(user=self.user).aggregate(
                min_val=models.Min('value'),
            )['min_val']

        rating = (
            Rating.objects.select_related('item')
            .filter(value=result_value)
            .latest('created_at')
        )
        return rating.item

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        item = self.object

        ratings_stats = item.ratings.aggregate(
            avg=models.Avg('value'),
            count=models.Count('id'),
            max=models.Max('value'),
            min=models.Min('value'),
        )
        max_user = (
            Rating.objects.select_related('user')
            .filter(value=ratings_stats['max'])
            .latest('created_at')
        )

        min_user = (
            Rating.objects.select_related('user')
            .filter(value=ratings_stats['min'])
            .latest('created_at')
        )

        context.update(
            {
                'avg_rating': ratings_stats['avg'],
                'ratings_count': ratings_stats['count'],
                'user_rating': self.get_user_rating(),
                'rating_form': self.get_rating_form(),
                'max_user': max_user,
                'min_user': min_user,
            },
        )
        return context

    def get_user_rating(self):
        if self.request.user.is_authenticated:
            return Rating.objects.filter(
                item=self.object,
                user=self.request.user,
            ).first()

        return None

    def get_rating_form(self):
        if self.request.user.is_authenticated:
            return RatingForm(instance=self.get_user_rating())

        return None

    @method_decorator(login_required)
    @method_decorator(require_http_methods(['POST']))
    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        user_rating = self.get_user_rating()
        rating_form = RatingForm(request.POST, instance=user_rating)

        if rating_form.is_valid():
            rating = rating_form.save(commit=False)
            rating.user = request.user
            rating.item = self.object
            rating.save()
            return redirect('catalog:item', pk=self.object.id)

        context = self.get_context_data()
        context['rating_form'] = rating_form
        return self.render_to_response(context)


class ItemListView(ListView):
    model = Item
    template_name = 'catalog/item_list.html'
    context_object_name = 'items'

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('users:login')

        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):

        username = self.request.user
        tags_prefetch = models.Prefetch(
            'tags',
            queryset=Tag.objects.filter(is_published=True).only(
                'name',
            ),
        )
        only_fields = [
            'name',
            'category__name',
            'text',
            'main_image',
            'tags__name',
        ]
        base_rating = Rating.objects.filter(item=models.OuterRef('pk'))
        sub_query = models.Subquery(
            base_rating.order_by('created_at').values('value')[:1],
        )
        base_query = Item.objects.filter(
            ratings__user=username,
        ).annotate(
            first_rating_value=sub_query,
        )
        return (
            base_query.select_related('category', 'main_image')
            .prefetch_related(
                tags_prefetch,
            )
            .only(*only_fields)
            .order_by('-ratings__value')
        )


class UserStatsListView(LoginRequiredMixin, ListView):
    model = User
    template_name = 'statistics/stats.html'
    context_object_name = 'users'

    def get_queryset(self):
        base_query = User.objects.filter(
            is_active=True,
        ).annotate(
            ratings_count=models.Count('ratings'),
            avg_rating=models.Avg('ratings__value'),
        )

        return base_query.order_by('-ratings_count')
