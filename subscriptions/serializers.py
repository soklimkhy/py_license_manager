from rest_framework import serializers
from .models import Product, SubscriptionPlan

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'name', 'description']

class SubscriptionPlanSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    product_id = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.all(), source='product', write_only=True
    )

    class Meta:
        model = SubscriptionPlan
        fields = ['id', 'product', 'product_id', 'name', 'duration_months', 'price']
