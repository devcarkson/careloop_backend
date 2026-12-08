from django.urls import path
from django.views.generic import TemplateView
from feedback.views import FeedbackListView, FeedbackDetailView, public_feedback_create, PublicFeedbackFormView

urlpatterns = [
    path('', FeedbackListView.as_view(), name='feedback-list'),
    path('<int:pk>/', FeedbackDetailView.as_view(), name='feedback-detail'),
    path('public/', PublicFeedbackFormView.as_view(), name='public-feedback-form'),
    path('public/submit/', public_feedback_create, name='public-feedback-create'),
]