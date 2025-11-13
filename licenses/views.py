from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import LicenseKey, Device
from .serializers import LicenseKeySerializer, DeviceSerializer

class LicenseKeyViewSet(viewsets.ModelViewSet):
    serializer_class = LicenseKeySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """Users can only see their own licenses."""
        return LicenseKey.objects.filter(user=self.request.user).select_related('product', 'plan')

    def perform_create(self, serializer):
        """Automatically assign the license to the current user."""
        serializer.save(user=self.request.user)

    @action(detail=True, methods=['post'])
    def activate_device(self, request, pk=None):
        """Activate a new device for this license."""
        license_key = self.get_object()
        
        if not license_key.can_add_device():
            return Response(
                {'error': 'Maximum device limit reached'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        device_name = request.data.get('device_name')
        device_id = request.data.get('device_id')
        
        if not device_name or not device_id:
            return Response(
                {'error': 'device_name and device_id are required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        device = Device.objects.create(
            license_key=license_key,
            device_name=device_name,
            device_id=device_id
        )
        license_key.used_devices += 1
        license_key.save()
        
        return Response(DeviceSerializer(device).data, status=status.HTTP_201_CREATED)

class DeviceViewSet(viewsets.ModelViewSet):
    serializer_class = DeviceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """Users can only see devices for their own licenses."""
        return Device.objects.filter(license_key__user=self.request.user).select_related('license_key')
