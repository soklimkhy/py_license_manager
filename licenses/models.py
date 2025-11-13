import uuid
from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone
from accounts.models import CustomUser
from subscriptions.models import Product, SubscriptionPlan

class LicenseKey(models.Model):
    key = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    user = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True, related_name="licenses")
    plan = models.ForeignKey(SubscriptionPlan, on_delete=models.CASCADE, related_name="licenses")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="licenses")
    max_devices = models.IntegerField(default=3)
    used_devices = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()

    def clean(self):
        """Validate license key data."""
        if self.used_devices > self.max_devices:
            raise ValidationError({
                'used_devices': 'Used devices cannot exceed max devices.'
            })
        if self.expires_at and self.created_at and self.expires_at <= self.created_at:
            raise ValidationError({
                'expires_at': 'Expiration date must be after creation date.'
            })

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def is_expired(self):
        """Check if the license has expired."""
        return timezone.now() > self.expires_at

    def can_add_device(self):
        """Check if another device can be added."""
        return self.used_devices < self.max_devices

    def __str__(self):
        return str(self.key)


class Device(models.Model):
    license_key = models.ForeignKey(LicenseKey, on_delete=models.CASCADE, related_name="devices")
    device_name = models.CharField(max_length=255)
    device_id = models.CharField(max_length=255)
    activated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.device_name} ({self.device_id})"
