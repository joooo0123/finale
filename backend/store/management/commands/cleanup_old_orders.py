from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from store.models import Order


class Command(BaseCommand):
    help = 'تنظيف الطلبات القديمة'

    def add_arguments(self, parser):
        parser.add_argument('--days', type=int, default=30, help='عدد الأيام للاحتفاظ بالطلبات')
        parser.add_argument('--status', type=str, default='cancelled', help='حالة الطلبات المراد حذفها')
        parser.add_argument('--dry-run', action='store_true', help='عرض الطلبات التي سيتم حذفها دون حذفها')

    def handle(self, *args, **options):
        days = options['days']
        status = options['status']
        dry_run = options['dry_run']
        
        cutoff_date = timezone.now() - timedelta(days=days)
        
        print(f"🧹 تنظيف الطلبات القديمة...")
        print(f"📅 تاريخ القطع: {cutoff_date.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"📊 حالة الطلبات: {status}")
        
        # البحث عن الطلبات المراد حذفها
        old_orders = Order.objects.filter(
            status=status,
            created_at__lt=cutoff_date
        )
        
        count = old_orders.count()
        print(f"🔍 تم العثور على {count} طلب قديم")
        
        if count == 0:
            print("✅ لا توجد طلبات قديمة للحذف")
            return
        
        if dry_run:
            print("🔍 الطلبات التي سيتم حذفها:")
            for order in old_orders[:10]:  # عرض أول 10 طلبات
                print(f"   - طلب #{order.id}: {order.customer_name} ({order.created_at.strftime('%Y-%m-%d')})")
            if count > 10:
                print(f"   ... و {count - 10} طلب آخر")
            print("💡 استخدم --dry-run=false لحذف الطلبات فعلياً")
        else:
            # حذف الطلبات
            deleted_count = 0
            for order in old_orders:
                order.delete()
                deleted_count += 1
            
            print(f"✅ تم حذف {deleted_count} طلب قديم")
        
        print("🎉 تم الانتهاء من التنظيف!")
