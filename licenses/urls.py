from rest_framework.routers import DefaultRouter
from .views import LicenseKeyViewSet, DeviceViewSet

router = DefaultRouter()
router.register(r'licenses', LicenseKeyViewSet, basename='license')
router.register(r'devices', DeviceViewSet, basename='device')

urlpatterns = router.urls
