from django.urls import path
from django.views.generic import TemplateView
from feedback.views import (
    FeedbackListView, FeedbackDetailView, public_feedback_create, 
    PublicFeedbackFormView, feedback_search, mark_feedback_read, mark_all_feedback_read
)

urlpatterns = [
    path('', FeedbackListView.as_view(), name='feedback-list'),
    path('<int:pk>/', FeedbackDetailView.as_view(), name='feedback-detail'),
    path('<int:pk>/read/', mark_feedback_read, name='mark-feedback-read'),
    path('read-all/', mark_all_feedback_read, name='mark-all-feedback-read'),
    path('public/', PublicFeedbackFormView.as_view(), name='public-feedback-form'),
    path('public/submit/', public_feedback_create, name='public-feedback-create'),
    path('search/', feedback_search, name='feedback-search'),
]
