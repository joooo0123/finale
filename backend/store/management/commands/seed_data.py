from django.core.management.base import BaseCommand
from store.models import Product


class Command(BaseCommand):
    help = 'إضافة بيانات تجريبية للمنتجات'

    def handle(self, *args, **options):
        # بيانات تجريبية للمنتجات
        sample_products = [
            {
                'name': 'قميص قطني أزرق',
                'description': 'قميص قطني مريح ومناسب للاستخدام اليومي',
                'price': 150.00,
                'image': 'https://images.unsplash.com/photo-1596755094514-f87e34085b2c?w=500',
                'category': 'قمصان',
                'sizes': ['S', 'M', 'L', 'XL']
            },
            {
                'name': 'بنطلون جينز أسود',
                'description': 'بنطلون جينز كلاسيكي أنيق',
                'price': 250.00,
                'image': 'https://images.unsplash.com/photo-1542272604-787c3835535d?w=500',
                'category': 'بناطيل',
                'sizes': ['28', '30', '32', '34', '36']
            },
            {
                'name': 'فستان صيفي وردي',
                'description': 'فستان صيفي أنيق ومناسب للمناسبات',
                'price': 200.00,
                'image': 'https://images.unsplash.com/photo-1595777457583-95e059d581b8?w=500',
                'category': 'فساتين',
                'sizes': ['S', 'M', 'L']
            },
            {
                'name': 'جاكيت شتوي رمادي',
                'description': 'جاكيت شتوي دافئ وأنيق',
                'price': 400.00,
                'image': 'https://images.unsplash.com/photo-1551028719-00167b16eac5?w=500',
                'category': 'جاكيتات',
                'sizes': ['S', 'M', 'L', 'XL']
            },
            {
                'name': 'تيشيرت أبيض',
                'description': 'تيشيرت قطني بسيط وأنيق',
                'price': 80.00,
                'image': 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=500',
                'category': 'تيشيرتات',
                'sizes': ['S', 'M', 'L', 'XL', 'XXL']
            }
        ]

        for product_data in sample_products:
            product, created = Product.objects.get_or_create(
                name=product_data['name'],
                defaults=product_data
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'تم إضافة المنتج: {product.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'المنتج موجود بالفعل: {product.name}')
                )

        self.stdout.write(
            self.style.SUCCESS('تم إضافة البيانات التجريبية بنجاح!')
        )
