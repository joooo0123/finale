from django.core.management.base import BaseCommand
from django.db import connection
from store.models import Product, Order, OrderItem


class Command(BaseCommand):
    help = 'تحسين قاعدة البيانات'

    def add_arguments(self, parser):
        parser.add_argument('--analyze', action='store_true', help='تحليل قاعدة البيانات فقط')
        parser.add_argument('--vacuum', action='store_true', help='تنظيف قاعدة البيانات')

    def handle(self, *args, **options):
        analyze_only = options.get('analyze')
        vacuum = options.get('vacuum')
        
        print("🔧 تحسين قاعدة البيانات...")
        print("=" * 50)
        
        # تحليل قاعدة البيانات
        self.analyze_database()
        
        if not analyze_only:
            # تنظيف قاعدة البيانات
            if vacuum:
                self.vacuum_database()
            
            # تحسين الفهارس
            self.optimize_indexes()
            
            # تحليل الإحصائيات
            self.analyze_statistics()
        
        print("\n✅ تم الانتهاء من تحسين قاعدة البيانات")

    def analyze_database(self):
        """تحليل قاعدة البيانات"""
        print("\n📊 تحليل قاعدة البيانات:")
        
        with connection.cursor() as cursor:
            # حجم قاعدة البيانات
            cursor.execute("SELECT pg_size_pretty(pg_database_size(current_database()))")
            db_size = cursor.fetchone()[0]
            print(f"   📊 حجم قاعدة البيانات: {db_size}")
            
            # عدد الجداول
            cursor.execute("""
                SELECT COUNT(*) FROM information_schema.tables 
                WHERE table_schema = 'public'
            """)
            table_count = cursor.fetchone()[0]
            print(f"   📊 عدد الجداول: {table_count}")
            
            # حجم الجداول
            cursor.execute("""
                SELECT 
                    schemaname,
                    tablename,
                    pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) as size
                FROM pg_tables 
                WHERE schemaname = 'public'
                ORDER BY pg_total_relation_size(schemaname||'.'||tablename) DESC
            """)
            tables = cursor.fetchall()
            
            print("   📊 حجم الجداول:")
            for table in tables:
                print(f"      - {table[1]}: {table[2]}")

    def vacuum_database(self):
        """تنظيف قاعدة البيانات"""
        print("\n🧹 تنظيف قاعدة البيانات:")
        
        with connection.cursor() as cursor:
            try:
                # VACUUM ANALYZE
                cursor.execute("VACUUM ANALYZE")
                print("   ✅ تم تنظيف قاعدة البيانات")
            except Exception as e:
                print(f"   ❌ فشل في تنظيف قاعدة البيانات: {e}")

    def optimize_indexes(self):
        """تحسين الفهارس"""
        print("\n🔍 تحسين الفهارس:")
        
        # فحص الفهارس المفقودة
        with connection.cursor() as cursor:
            # فحص فهارس المنتجات
            cursor.execute("""
                SELECT indexname FROM pg_indexes 
                WHERE tablename = 'store_product'
            """)
            product_indexes = cursor.fetchall()
            
            if not product_indexes:
                print("   ⚠️ لا توجد فهارس لجدول المنتجات")
            else:
                print(f"   ✅ عدد فهارس المنتجات: {len(product_indexes)}")
            
            # فحص فهارس الطلبات
            cursor.execute("""
                SELECT indexname FROM pg_indexes 
                WHERE tablename = 'store_order'
            """)
            order_indexes = cursor.fetchall()
            
            if not order_indexes:
                print("   ⚠️ لا توجد فهارس لجدول الطلبات")
            else:
                print(f"   ✅ عدد فهارس الطلبات: {len(order_indexes)}")

    def analyze_statistics(self):
        """تحليل الإحصائيات"""
        print("\n📈 تحليل الإحصائيات:")
        
        # إحصائيات المنتجات
        product_stats = Product.objects.aggregate(
            total=Count('id'),
            active=Count('id', filter=Q(is_active=True)),
            inactive=Count('id', filter=Q(is_active=False))
        )
        
        print(f"   📊 المنتجات:")
        print(f"      - إجمالي: {product_stats['total']}")
        print(f"      - نشطة: {product_stats['active']}")
        print(f"      - غير نشطة: {product_stats['inactive']}")
        
        # إحصائيات الطلبات
        order_stats = Order.objects.aggregate(
            total=Count('id'),
            pending=Count('id', filter=Q(status='pending')),
            confirmed=Count('id', filter=Q(status='confirmed')),
            shipped=Count('id', filter=Q(status='shipped')),
            delivered=Count('id', filter=Q(status='delivered')),
            cancelled=Count('id', filter=Q(status='cancelled'))
        )
        
        print(f"   📊 الطلبات:")
        print(f"      - إجمالي: {order_stats['total']}")
        print(f"      - في الانتظار: {order_stats['pending']}")
        print(f"      - مؤكدة: {order_stats['confirmed']}")
        print(f"      - تم الشحن: {order_stats['shipped']}")
        print(f"      - تم التسليم: {order_stats['delivered']}")
        print(f"      - ملغية: {order_stats['cancelled']}")
        
        # إحصائيات عناصر الطلبات
        order_item_count = OrderItem.objects.count()
        print(f"   📊 عناصر الطلبات: {order_item_count}")
