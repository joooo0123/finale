from django.core.management.base import BaseCommand
import csv
from datetime import datetime
from store.models import Order, OrderItem


class Command(BaseCommand):
    help = 'تصدير الطلبات إلى ملف CSV'

    def add_arguments(self, parser):
        parser.add_argument('--output', type=str, help='مسار ملف CSV')
        parser.add_argument('--status', type=str, help='فلترة حسب الحالة')
        parser.add_argument('--date-from', type=str, help='من تاريخ (YYYY-MM-DD)')
        parser.add_argument('--date-to', type=str, help='إلى تاريخ (YYYY-MM-DD)')

    def handle(self, *args, **options):
        output_file = options.get('output') or f'orders_export_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
        
        print(f"📊 تصدير الطلبات إلى: {output_file}")
        
        # فلترة الطلبات
        orders = Order.objects.all()
        
        if options.get('status'):
            orders = orders.filter(status=options['status'])
            print(f"🔍 فلترة حسب الحالة: {options['status']}")
        
        if options.get('date_from'):
            orders = orders.filter(created_at__gte=options['date_from'])
            print(f"📅 من تاريخ: {options['date_from']}")
        
        if options.get('date_to'):
            orders = orders.filter(created_at__lte=options['date_to'])
            print(f"📅 إلى تاريخ: {options['date_to']}")
        
        # إنشاء ملف CSV
        with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = [
                'order_id', 'customer_name', 'phone_number', 'address',
                'total_price', 'status', 'created_at', 'product_name',
                'product_price', 'size', 'quantity'
            ]
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            writer.writeheader()
            
            for order in orders:
                # الحصول على عناصر الطلب
                order_items = OrderItem.objects.filter(order=order)
                
                if order_items.exists():
                    # كتابة كل عنصر في سطر منفصل
                    for item in order_items:
                        writer.writerow({
                            'order_id': order.id,
                            'customer_name': order.customer_name,
                            'phone_number': order.phone_number,
                            'address': order.address,
                            'total_price': order.total_price,
                            'status': order.status,
                            'created_at': order.created_at.strftime('%Y-%m-%d %H:%M:%S'),
                            'product_name': item.product_name,
                            'product_price': item.product_price,
                            'size': item.size,
                            'quantity': item.quantity
                        })
                else:
                    # طلب بدون عناصر
                    writer.writerow({
                        'order_id': order.id,
                        'customer_name': order.customer_name,
                        'phone_number': order.phone_number,
                        'address': order.address,
                        'total_price': order.total_price,
                        'status': order.status,
                        'created_at': order.created_at.strftime('%Y-%m-%d %H:%M:%S'),
                        'product_name': '',
                        'product_price': '',
                        'size': '',
                        'quantity': ''
                    })
        
        print(f"✅ تم تصدير {orders.count()} طلب إلى {output_file}")
