from rest_framework import serializers
from .models import LicenseKey, Device

class LicenseKeySerializer(serializers.ModelSerializer):
    key = serializers.UUIDField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)
    plan_name = serializers.CharField(source='plan.name', read_only=True)
    is_expired = serializers.SerializerMethodField()
    can_add_device = serializers.SerializerMethodField()

    class Meta:
        model = LicenseKey
        fields = [
            'id', 'key', 'user', 'plan', 'plan_name', 'product', 'product_name',
            'max_devices', 'used_devices', 'is_active', 'created_at', 'expires_at',
            'is_expired', 'can_add_device'
        ]
        read_only_fields = ['key', 'created_at', 'used_devices']

    def get_is_expired(self, obj):
        return obj.is_expired()

    def get_can_add_device(self, obj):
        return obj.can_add_device()

class DeviceSerializer(serializers.ModelSerializer):
    activated_at = serializers.DateTimeField(read_only=True)
    license_key_value = serializers.UUIDField(source='license_key.key', read_only=True)

    class Meta:
        model = Device
        fields = ['id', 'license_key', 'license_key_value', 'device_name', 'device_id', 'activated_at']
        read_only_fields = ['activated_at']
