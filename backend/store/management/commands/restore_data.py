from django.core.management.base import BaseCommand
import json
from store.models import Product, Order, OrderItem


class Command(BaseCommand):
    help = 'استعادة البيانات من النسخ الاحتياطي'

    def add_arguments(self, parser):
        parser.add_argument('--input', type=str, required=True, help='مسار ملف النسخ الاحتياطي')
        parser.add_argument('--clear', action='store_true', help='مسح البيانات الموجودة قبل الاستعادة')

    def handle(self, *args, **options):
        input_file = options['input']
        clear_data = options['clear']
        
        print(f"🔄 استعادة البيانات من: {input_file}")
        
        try:
            with open(input_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except FileNotFoundError:
            print(f"❌ ملف النسخ الاحتياطي غير موجود: {input_file}")
            return
        except json.JSONDecodeError:
            print(f"❌ ملف النسخ الاحتياطي تالف")
            return
        
        if clear_data:
            print("🗑️ مسح البيانات الموجودة...")
            OrderItem.objects.all().delete()
            Order.objects.all().delete()
            Product.objects.all().delete()
        
        # استعادة المنتجات
        print("📦 استعادة المنتجات...")
        for product_data in data.get('products', []):
            Product.objects.get_or_create(
                id=product_data['id'],
                defaults={
                    'name': product_data['name'],
                    'description': product_data['description'],
                    'price': product_data['price'],
                    'image': product_data['image'],
                    'category': product_data['category'],
                    'sizes': product_data['sizes'],
                    'is_active': product_data['is_active']
                }
            )
        
        # استعادة الطلبات
        print("🛒 استعادة الطلبات...")
        for order_data in data.get('orders', []):
            Order.objects.get_or_create(
                id=order_data['id'],
                defaults={
                    'customer_name': order_data['customer_name'],
                    'phone_number': order_data['phone_number'],
                    'address': order_data['address'],
                    'total_price': order_data['total_price'],
                    'status': order_data['status'],
                    'notes': order_data.get('notes', '')
                }
            )
        
        # استعادة عناصر الطلبات
        print("📋 استعادة عناصر الطلبات...")
        for item_data in data.get('order_items', []):
            try:
                order = Order.objects.get(id=item_data['order_id'])
                OrderItem.objects.get_or_create(
                    id=item_data['id'],
                    defaults={
                        'order': order,
                        'product_name': item_data['product_name'],
                        'product_price': item_data['product_price'],
                        'product_image': item_data['product_image'],
                        'size': item_data['size'],
                        'quantity': item_data['quantity']
                    }
                )
            except Order.DoesNotExist:
                print(f"⚠️ طلب غير موجود: {item_data['order_id']}")
        
        print("✅ تم استعادة البيانات بنجاح!")
        print(f"📊 إحصائيات البيانات المستعادة:")
        print(f"   - المنتجات: {Product.objects.count()}")
        print(f"   - الطلبات: {Order.objects.count()}")
        print(f"   - عناصر الطلبات: {OrderItem.objects.count()}")
