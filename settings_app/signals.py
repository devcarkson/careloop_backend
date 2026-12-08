from django.db.models.signals import post_save
from django.dispatch import receiver
from settings_app.models import Notification
from customers.models import Customer, CheckIn, Complaint
from feedback.models import Feedback


@receiver(post_save, sender=Customer)
def create_customer_notification(sender, instance, created, **kwargs):
    if created:
        Notification.objects.create(
            user=instance.user,
            title='New customer added',
            message=f'{instance.full_name} was added to your customers.',
        )


@receiver(post_save, sender=Feedback)
def create_feedback_notification(sender, instance, created, **kwargs):
    if created:
        Notification.objects.create(
            user=instance.user,
            title='New feedback received',
            message=f'Feedback from {instance.customer_name} regarding {instance.service}.',
        )


@receiver(post_save, sender=CheckIn)
def create_checkin_notification(sender, instance, created, **kwargs):
    if created:
        Notification.objects.create(
            user=instance.user,
            title='New check-in',
            message=f'{instance.customer_name} checked in.',
        )


@receiver(post_save, sender=Complaint)
def create_complaint_notification(sender, instance, created, **kwargs):
    if created:
        Notification.objects.create(
            user=instance.user,
            title='New complaint',
            message=f'{instance.customer_name} filed a complaint: {instance.subject}.',
        )
