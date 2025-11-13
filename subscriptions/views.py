from rest_framework import generics, permissions
from .models import Product, SubscriptionPlan
from .serializers import ProductSerializer, SubscriptionPlanSerializer

# List all products (GET)
class ProductListView(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticated]  # require JWT token

# List all subscription plans and create new (GET, POST)
class SubscriptionPlanListCreateView(generics.ListCreateAPIView):
    queryset = SubscriptionPlan.objects.all()
    serializer_class = SubscriptionPlanSerializer
    permission_classes = [permissions.IsAuthenticated]  # require JWT token

# Retrieve single subscription plan (GET)
class SubscriptionPlanDetailView(generics.RetrieveAPIView):
    queryset = SubscriptionPlan.objects.all()
    serializer_class = SubscriptionPlanSerializer
    permission_classes = [permissions.IsAuthenticated]  # require JWT token
