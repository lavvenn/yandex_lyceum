__all__ = ()

from users.models import User


class UserProxyMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if hasattr(request, 'user') and request.user.is_authenticated:
            user_id = request.user.id
            request.user = User.objects.get(id=user_id)

        return self.get_response(request)
