from django.core.management.base import BaseCommand
from subscriptions.models import Product, SubscriptionPlan
from decimal import Decimal


class Command(BaseCommand):
    help = 'Create sample products and subscription plans'

    def handle(self, *args, **kwargs):
        # Create Products
        product1, created = Product.objects.get_or_create(
            name="Premium Software",
            defaults={'description': "Full-featured premium software package with all advanced features"}
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'Created product: {product1.name}'))
        else:
            self.stdout.write(f'Product already exists: {product1.name}')

        product2, created = Product.objects.get_or_create(
            name="Basic Software",
            defaults={'description': "Essential features for basic usage"}
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'Created product: {product2.name}'))
        else:
            self.stdout.write(f'Product already exists: {product2.name}')

        product3, created = Product.objects.get_or_create(
            name="Enterprise Software",
            defaults={'description': "Enterprise-grade solution with unlimited features"}
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'Created product: {product3.name}'))
        else:
            self.stdout.write(f'Product already exists: {product3.name}')

        # Create Subscription Plans for Premium Software
        plans = [
            {
                'product': product1,
                'name': 'Monthly Plan',
                'duration_months': 1,
                'price': Decimal('29.99')
            },
            {
                'product': product1,
                'name': 'Quarterly Plan',
                'duration_months': 3,
                'price': Decimal('79.99')
            },
            {
                'product': product1,
                'name': 'Annual Plan',
                'duration_months': 12,
                'price': Decimal('299.99')
            },
            # Basic Software Plans
            {
                'product': product2,
                'name': 'Monthly Plan',
                'duration_months': 1,
                'price': Decimal('9.99')
            },
            {
                'product': product2,
                'name': 'Annual Plan',
                'duration_months': 12,
                'price': Decimal('99.99')
            },
            # Enterprise Software Plans
            {
                'product': product3,
                'name': 'Monthly Plan',
                'duration_months': 1,
                'price': Decimal('99.99')
            },
            {
                'product': product3,
                'name': 'Annual Plan',
                'duration_months': 12,
                'price': Decimal('999.99')
            },
        ]

        for plan_data in plans:
            plan, created = SubscriptionPlan.objects.get_or_create(
                product=plan_data['product'],
                name=plan_data['name'],
                defaults={
                    'duration_months': plan_data['duration_months'],
                    'price': plan_data['price']
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(
                    f'Created plan: {plan.product.name} - {plan.name} ({plan.duration_months} months) - ${plan.price}'
                ))
            else:
                self.stdout.write(
                    f'Plan already exists: {plan.product.name} - {plan.name}'
                )

        self.stdout.write(self.style.SUCCESS('\n✓ Sample data creation completed!'))
        self.stdout.write(f'Total Products: {Product.objects.count()}')
        self.stdout.write(f'Total Plans: {SubscriptionPlan.objects.count()}')
