from django.urls import path
from .views import ProductListView, SubscriptionPlanListCreateView, SubscriptionPlanDetailView

urlpatterns = [
    path('products/', ProductListView.as_view(), name='product-list'),
    path('plans/', SubscriptionPlanListCreateView.as_view(), name='subscription-plan-list-create'),
    path('plans/<int:pk>/', SubscriptionPlanDetailView.as_view(), name='subscription-plan-detail'),
]
