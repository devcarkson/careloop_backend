from django.db import models
from django.conf import settings


class Birthday(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='birthdays')
    name = models.CharField(max_length=200)
    month = models.CharField(max_length=20)
    day = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['month', 'day']
        unique_together = ['user', 'name', 'month', 'day']

    def __str__(self):
        return f"{self.name} - {self.month} {self.day}"