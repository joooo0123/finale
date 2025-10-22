from django.core.management.base import BaseCommand
from django.db import connection
from django.core.cache import cache
from django.conf import settings
import os
import psutil


class Command(BaseCommand):
    help = 'فحص حالة النظام'

    def handle(self, *args, **options):
        print("🔍 فحص حالة النظام...")
        print("=" * 50)
        
        # فحص قاعدة البيانات
        self.check_database()
        
        # فحص الذاكرة
        self.check_memory()
        
        # فحص القرص
        self.check_disk()
        
        # فحص الإعدادات
        self.check_settings()
        
        # فحص الملفات
        self.check_files()
        
        print("\n✅ تم الانتهاء من فحص النظام")

    def check_database(self):
        """فحص قاعدة البيانات"""
        print("\n🗄️ فحص قاعدة البيانات:")
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                print("   ✅ اتصال قاعدة البيانات: OK")
        except Exception as e:
            print(f"   ❌ اتصال قاعدة البيانات: FAILED - {e}")
        
        # فحص الجداول
        try:
            from store.models import Product, Order, OrderItem
            product_count = Product.objects.count()
            order_count = Order.objects.count()
            order_item_count = OrderItem.objects.count()
            
            print(f"   📊 المنتجات: {product_count}")
            print(f"   📊 الطلبات: {order_count}")
            print(f"   📊 عناصر الطلبات: {order_item_count}")
        except Exception as e:
            print(f"   ❌ فحص الجداول: FAILED - {e}")

    def check_memory(self):
        """فحص الذاكرة"""
        print("\n💾 فحص الذاكرة:")
        try:
            memory = psutil.virtual_memory()
            print(f"   📊 إجمالي الذاكرة: {memory.total / (1024**3):.2f} GB")
            print(f"   📊 الذاكرة المستخدمة: {memory.used / (1024**3):.2f} GB")
            print(f"   📊 الذاكرة المتاحة: {memory.available / (1024**3):.2f} GB")
            print(f"   📊 نسبة الاستخدام: {memory.percent}%")
            
            if memory.percent > 90:
                print("   ⚠️ تحذير: استخدام الذاكرة مرتفع!")
            else:
                print("   ✅ استخدام الذاكرة: OK")
        except Exception as e:
            print(f"   ❌ فحص الذاكرة: FAILED - {e}")

    def check_disk(self):
        """فحص القرص"""
        print("\n💿 فحص القرص:")
        try:
            disk = psutil.disk_usage('/')
            print(f"   📊 إجمالي المساحة: {disk.total / (1024**3):.2f} GB")
            print(f"   📊 المساحة المستخدمة: {disk.used / (1024**3):.2f} GB")
            print(f"   📊 المساحة المتاحة: {disk.free / (1024**3):.2f} GB")
            print(f"   📊 نسبة الاستخدام: {(disk.used / disk.total) * 100:.1f}%")
            
            if (disk.used / disk.total) * 100 > 90:
                print("   ⚠️ تحذير: مساحة القرص منخفضة!")
            else:
                print("   ✅ مساحة القرص: OK")
        except Exception as e:
            print(f"   ❌ فحص القرص: FAILED - {e}")

    def check_settings(self):
        """فحص الإعدادات"""
        print("\n⚙️ فحص الإعدادات:")
        
        # فحص DEBUG
        if settings.DEBUG:
            print("   ⚠️ تحذير: DEBUG = True (غير مناسب للإنتاج)")
        else:
            print("   ✅ DEBUG: False")
        
        # فحص SECRET_KEY
        if settings.SECRET_KEY == 'django-insecure-your-secret-key-here':
            print("   ⚠️ تحذير: SECRET_KEY افتراضي")
        else:
            print("   ✅ SECRET_KEY: مخصص")
        
        # فحص ALLOWED_HOSTS
        if '*' in settings.ALLOWED_HOSTS:
            print("   ⚠️ تحذير: ALLOWED_HOSTS يحتوي على '*'")
        else:
            print("   ✅ ALLOWED_HOSTS: محدود")
        
        # فحص CORS
        if hasattr(settings, 'CORS_ALLOW_ALL_ORIGINS') and settings.CORS_ALLOW_ALL_ORIGINS:
            print("   ⚠️ تحذير: CORS_ALLOW_ALL_ORIGINS = True")
        else:
            print("   ✅ CORS: محدود")

    def check_files(self):
        """فحص الملفات المهمة"""
        print("\n📁 فحص الملفات:")
        
        important_files = [
            'manage.py',
            'requirements.txt',
            'newshare_backend/settings.py',
            'store/models.py',
            'store/views.py',
            'store/urls.py'
        ]
        
        for file_path in important_files:
            if os.path.exists(file_path):
                print(f"   ✅ {file_path}")
            else:
                print(f"   ❌ {file_path}: مفقود")
        
        # فحص مجلدات مهمة
        important_dirs = [
            'store/migrations',
            'store/management/commands',
            'static',
            'media'
        ]
        
        for dir_path in important_dirs:
            if os.path.exists(dir_path):
                print(f"   ✅ {dir_path}/")
            else:
                print(f"   ❌ {dir_path}/: مفقود")
