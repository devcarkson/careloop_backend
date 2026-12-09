from django.views.generic import TemplateView
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from django.contrib.auth import get_user_model
from django.db.models import Q
from django.utils import timezone
from feedback.models import Feedback
from feedback.serializers import FeedbackSerializer, FeedbackCreateSerializer, FeedbackUpdateSerializer

User = get_user_model()


class FeedbackListView(generics.ListCreateAPIView):
    serializer_class = FeedbackSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Feedback.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return FeedbackCreateSerializer
        return FeedbackSerializer


class FeedbackDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = FeedbackSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Feedback.objects.filter(user=self.request.user)

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return FeedbackUpdateSerializer
        return FeedbackSerializer


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def mark_feedback_read(request, pk):
    try:
        feedback = Feedback.objects.get(pk=pk, user=request.user)
    except Feedback.DoesNotExist:
        return Response({'detail': 'Feedback not found.'}, status=404)
    feedback.is_read = True
    feedback.save()
    return Response({'detail': 'Marked as read.'})


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def mark_all_feedback_read(request):
    Feedback.objects.filter(user=request.user, is_read=False).update(is_read=True)
    return Response({'detail': 'All marked as read.'})


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def feedback_search(request):
    """Search feedbacks by customer name, service, or comments."""
    query = request.query_params.get('q', '').strip()
    limit = int(request.query_params.get('limit', 10))
    
    if not query:
        return Response([])
    
    feedbacks = Feedback.objects.filter(user=request.user).filter(
        Q(customer_name__icontains=query) |
        Q(service__icontains=query) |
        Q(comment__icontains=query)
    )[:limit]
    
    serializer = FeedbackSerializer(feedbacks, many=True)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([])
def public_feedback_create(request):
    serializer = FeedbackCreateSerializer(data=request.data)
    if serializer.is_valid():
        default_user = User.objects.filter(is_superuser=True).first()
        if not default_user:
            default_user = User.objects.first()
        serializer.save(user=default_user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PublicFeedbackFormView(TemplateView):
    template_name = 'public_feedback.html'