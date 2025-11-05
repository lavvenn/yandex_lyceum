from django.urls import path

from feedback.views import FeedbackFormView

app_name = 'feedback'

urlpatterns = [
    path('', FeedbackFormView.as_view(), name='feedback'),
]
