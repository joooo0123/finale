from django.core.management.base import BaseCommand
from django.core import serializers
import json
from datetime import datetime
from store.models import Product, Order, OrderItem


class Command(BaseCommand):
    help = 'نسخ احتياطي للبيانات'

    def add_arguments(self, parser):
        parser.add_argument('--output', type=str, help='مسار ملف النسخ الاحتياطي')

    def handle(self, *args, **options):
        output_file = options.get('output') or f'backup_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
        
        print(f"🔄 إنشاء نسخ احتياطي...")
        
        # جمع البيانات
        data = {
            'products': [],
            'orders': [],
            'order_items': [],
            'backup_date': datetime.now().isoformat()
        }
        
        # نسخ المنتجات
        products = Product.objects.all()
        for product in products:
            data['products'].append({
                'id': product.id,
                'name': product.name,
                'description': product.description,
                'price': float(product.price),
                'image': product.image,
                'category': product.category,
                'sizes': product.sizes,
                'is_active': product.is_active,
                'created_at': product.created_at.isoformat(),
                'updated_at': product.updated_at.isoformat()
            })
        
        # نسخ الطلبات
        orders = Order.objects.all()
        for order in orders:
            data['orders'].append({
                'id': order.id,
                'customer_name': order.customer_name,
                'phone_number': order.phone_number,
                'address': order.address,
                'total_price': float(order.total_price),
                'status': order.status,
                'notes': order.notes,
                'created_at': order.created_at.isoformat(),
                'updated_at': order.updated_at.isoformat()
            })
        
        # نسخ عناصر الطلبات
        order_items = OrderItem.objects.all()
        for item in order_items:
            data['order_items'].append({
                'id': item.id,
                'order_id': item.order.id,
                'product_name': item.product_name,
                'product_price': float(item.product_price),
                'product_image': item.product_image,
                'size': item.size,
                'quantity': item.quantity
            })
        
        # حفظ النسخ الاحتياطي
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        print(f"✅ تم إنشاء النسخ الاحتياطي: {output_file}")
        print(f"📊 إحصائيات النسخ الاحتياطي:")
        print(f"   - المنتجات: {len(data['products'])}")
        print(f"   - الطلبات: {len(data['orders'])}")
        print(f"   - عناصر الطلبات: {len(data['order_items'])}")
