from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model, login
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings
from django.utils.http import urlencode
from accounts.models import User, PasswordResetToken, VerificationToken
from accounts.serializers import (
    RegisterSerializer,
    LoginSerializer,
    UserSerializer,
    UpdateProfileSerializer,
    ChangePasswordSerializer,
    ForgotPasswordSerializer,
    ResetPasswordSerializer,
    VerifyEmailSerializer,
    ResendVerificationSerializer,
    CompleteSignupSerializer,
    MessageSerializer,
    MessageCreateSerializer,
)
from datetime import timedelta
from django.utils import timezone
import uuid

User = get_user_model()


def _send_email(subject, template_name, context, recipient):
    try:
        html_message = render_to_string(template_name, context)
        text_message = render_to_string(template_name.replace('.html', '.txt'), context)
        email = EmailMultiAlternatives(
            subject=subject,
            body=text_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[recipient],
        )
        email.attach_alternative(html_message, 'text/html')
        email.send(fail_silently=False)
    except Exception as e:
        import logging
        logger = logging.getLogger(__name__)
        logger.error(f'Failed to send email to {recipient}: {e}')


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        verification_token = str(uuid.uuid4())
        expires_at = timezone.now() + timedelta(hours=24)
        VerificationToken.objects.create(user=user, token=verification_token, expires_at=expires_at)

        verify_url = f"http://localhost:5173/verify/{verification_token}"
        _send_email(
            subject='Verify your email address',
            template_name='email/verification.html',
            context={
                'user': user,
                'verify_url': verify_url,
                'default_from_email': settings.DEFAULT_FROM_EMAIL,
            },
            recipient=user.email,
        )

        refresh = RefreshToken.for_user(user)
        return Response({
            'user': UserSerializer(user).data,
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }, status=status.HTTP_201_CREATED)


class LoginView(generics.GenericAPIView):
    serializer_class = LoginSerializer
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.validated_data['email']
        password = serializer.validated_data['password']
        user = User.objects.filter(email=email).first()
        if user is None or not user.check_password(password):
            return Response({'detail': 'Invalid email or password.'}, status=status.HTTP_401_UNAUTHORIZED)
        user.last_login = timezone.now()
        user.save(update_fields=['last_login'])
        refresh = RefreshToken.for_user(user)
        return Response({
            'user': UserSerializer(user).data,
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        })


class VerifyEmailView(generics.GenericAPIView):
    serializer_class = VerifyEmailSerializer
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        token = serializer.validated_data['token']
        try:
            verification_token = VerificationToken.objects.get(token=token, is_used=False)
        except VerificationToken.DoesNotExist:
            return Response({'detail': 'Invalid or expired verification token.'}, status=status.HTTP_400_BAD_REQUEST)
        if verification_token.expires_at < timezone.now():
            return Response({'detail': 'Verification token has expired.'}, status=status.HTTP_400_BAD_REQUEST)
        user = verification_token.user
        user.email_verified = True
        user.is_verified = True
        user.save()
        verification_token.is_used = True
        verification_token.save()
        return Response({'detail': 'Email verified successfully.'})


class ResendVerificationView(generics.GenericAPIView):
    serializer_class = ResendVerificationSerializer
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.validated_data.get('email')
        token = serializer.validated_data.get('token')
        user = None

        if email:
            user = User.objects.filter(email=email).first()
        elif token:
            try:
                verification_token = VerificationToken.objects.get(token=token)
                user = verification_token.user
            except VerificationToken.DoesNotExist:
                pass

        if user:
            VerificationToken.objects.filter(user=user).delete()
            verification_token = str(uuid.uuid4())
            expires_at = timezone.now() + timedelta(hours=24)
            VerificationToken.objects.create(user=user, token=verification_token, expires_at=expires_at)
            verify_url = f"http://localhost:5173/verify/{verification_token}"
            _send_email(
                subject='Verify your email address',
                template_name='email/resend_verification.html',
                context={
                    'user': user,
                    'verify_url': verify_url,
                    'default_from_email': settings.DEFAULT_FROM_EMAIL,
                },
                recipient=user.email,
            )
        return Response({'detail': 'If an account with that email exists, a verification email has been sent.'})


class CompleteSignupView(generics.GenericAPIView):
    serializer_class = CompleteSignupSerializer
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.validated_data['email']
        first_name = serializer.validated_data['first_name']
        last_name = serializer.validated_data['last_name']
        user = User.objects.filter(email=email).first()
        if not user:
            return Response({'detail': 'User not found.'}, status=status.HTTP_404_NOT_FOUND)
        user.first_name = first_name
        user.last_name = last_name
        user.save()
        refresh = RefreshToken.for_user(user)
        return Response({
            'user': UserSerializer(user).data,
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        })


class UserProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return UpdateProfileSerializer
        return UserSerializer


class ChangePasswordView(generics.UpdateAPIView):
    serializer_class = ChangePasswordSerializer
    permission_classes = [IsAuthenticated]

    def update(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = request.user
        if not user.check_password(serializer.validated_data['current_password']):
            return Response({'detail': 'Current password is incorrect.'}, status=status.HTTP_400_BAD_REQUEST)
        user.set_password(serializer.validated_data['new_password'])
        user.save()
        return Response({'detail': 'Password changed successfully.'})


class ForgotPasswordView(generics.GenericAPIView):
    serializer_class = ForgotPasswordSerializer
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.validated_data['email']
        user = User.objects.filter(email=email).first()
        if user:
            token = str(uuid.uuid4())
            expires_at = timezone.now() + timedelta(hours=1)
            PasswordResetToken.objects.filter(user=user).delete()
            PasswordResetToken.objects.create(user=user, token=token, expires_at=expires_at)
            params = urlencode({'token': token})
            reset_url = f"http://localhost:5173/newPassword/{user.email}?{params}"
            _send_email(
                subject='Password Reset Request',
                template_name='email/password_reset.html',
                context={
                    'user': user,
                    'reset_url': reset_url,
                    'default_from_email': settings.DEFAULT_FROM_EMAIL,
                },
                recipient=user.email,
            )
        return Response({'detail': 'If an account with that email exists, a password reset link has been sent.'})


class ResetPasswordView(generics.GenericAPIView):
    serializer_class = ResetPasswordSerializer
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        token = serializer.validated_data['token']
        try:
            reset_token = PasswordResetToken.objects.get(token=token, is_used=False)
        except PasswordResetToken.DoesNotExist:
            return Response({'detail': 'Invalid or expired token.'}, status=status.HTTP_400_BAD_REQUEST)
        if reset_token.expires_at < timezone.now():
            return Response({'detail': 'Token has expired.'}, status=status.HTTP_400_BAD_REQUEST)
        user = reset_token.user
        user.set_password(serializer.validated_data['new_password'])
        user.save()
        reset_token.is_used = True
        reset_token.save()
        return Response({'detail': 'Password has been reset successfully.'})


class MessageListView(generics.ListCreateAPIView):
    serializer_class = MessageSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Message.objects.filter(user=self.request.user)

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return MessageCreateSerializer
        return MessageSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class MessageDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = MessageSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Message.objects.filter(user=self.request.user)