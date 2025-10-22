from django.core.management.base import BaseCommand
from django.db.models import Sum, Count, Avg
from datetime import datetime, timedelta
from store.models import Product, Order, OrderItem


class Command(BaseCommand):
    help = 'إنشاء تقرير إحصائي'

    def add_arguments(self, parser):
        parser.add_argument('--days', type=int, default=30, help='عدد الأيام للتحليل')
        parser.add_argument('--output', type=str, help='مسار ملف التقرير')

    def handle(self, *args, **options):
        days = options['days']
        output_file = options.get('output')
        
        print(f"📊 إنشاء تقرير إحصائي للـ {days} يوم الماضية...")
        
        # حساب التواريخ
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)
        
        # إحصائيات المنتجات
        total_products = Product.objects.count()
        active_products = Product.objects.filter(is_active=True).count()
        
        # إحصائيات الطلبات
        total_orders = Order.objects.count()
        recent_orders = Order.objects.filter(created_at__gte=start_date).count()
        
        # إحصائيات مالية
        total_revenue = Order.objects.aggregate(
            total=Sum('total_price')
        )['total'] or 0
        
        recent_revenue = Order.objects.filter(
            created_at__gte=start_date
        ).aggregate(
            total=Sum('total_price')
        )['total'] or 0
        
        # متوسط قيمة الطلب
        avg_order_value = Order.objects.aggregate(
            avg=Avg('total_price')
        )['avg'] or 0
        
        # الطلبات حسب الحالة
        orders_by_status = Order.objects.values('status').annotate(
            count=Count('id')
        ).order_by('-count')
        
        # المنتجات الأكثر مبيعاً
        top_products = OrderItem.objects.values('product_name').annotate(
            total_quantity=Sum('quantity'),
            total_revenue=Sum('product_price')
        ).order_by('-total_quantity')[:10]
        
        # إنشاء التقرير
        report = f"""
# تقرير إحصائي - NewShare
تاريخ الإنشاء: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
فترة التحليل: {start_date.strftime('%Y-%m-%d')} إلى {end_date.strftime('%Y-%m-%d')}

## 📦 إحصائيات المنتجات
- إجمالي المنتجات: {total_products}
- المنتجات النشطة: {active_products}
- المنتجات غير النشطة: {total_products - active_products}

## 🛒 إحصائيات الطلبات
- إجمالي الطلبات: {total_orders}
- الطلبات في الفترة المحددة: {recent_orders}
- متوسط قيمة الطلب: {avg_order_value:.2f} جنيه

## 💰 الإحصائيات المالية
- إجمالي الإيرادات: {total_revenue:.2f} جنيه
- الإيرادات في الفترة المحددة: {recent_revenue:.2f} جنيه

## 📊 الطلبات حسب الحالة
"""
        
        for status_data in orders_by_status:
            status_name = dict(Order.STATUS_CHOICES).get(status_data['status'], status_data['status'])
            report += f"- {status_name}: {status_data['count']} طلب\n"
        
        report += "\n## 🏆 المنتجات الأكثر مبيعاً\n"
        for i, product in enumerate(top_products, 1):
            report += f"{i}. {product['product_name']}: {product['total_quantity']} قطعة ({product['total_revenue']:.2f} جنيه)\n"
        
        # حفظ التقرير
        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(report)
            print(f"✅ تم حفظ التقرير في: {output_file}")
        else:
            print(report)
        
        print("🎉 تم إنشاء التقرير بنجاح!")
