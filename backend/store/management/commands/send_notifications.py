from django.core.management.base import BaseCommand
from django.core.mail import send_mail
from django.conf import settings
from store.models import Order, AdminUser


class Command(BaseCommand):
    help = 'إرسال إشعارات للطلبات الجديدة'

    def add_arguments(self, parser):
        parser.add_argument('--order-id', type=int, help='رقم الطلب المحدد')
        parser.add_argument('--test', action='store_true', help='إرسال إشعار تجريبي')

    def handle(self, *args, **options):
        order_id = options.get('order_id')
        test_mode = options.get('test')
        
        if test_mode:
            print("🧪 إرسال إشعار تجريبي...")
            self.send_test_notification()
            return
        
        if order_id:
            # إرسال إشعار لطلب محدد
            try:
                order = Order.objects.get(id=order_id)
                self.send_order_notification(order)
                print(f"✅ تم إرسال إشعار لطلب #{order.id}")
            except Order.DoesNotExist:
                print(f"❌ طلب غير موجود: #{order_id}")
        else:
            # إرسال إشعارات للطلبات الجديدة
            print("📧 إرسال إشعارات للطلبات الجديدة...")
            new_orders = Order.objects.filter(status='pending')
            
            for order in new_orders:
                self.send_order_notification(order)
                print(f"✅ تم إرسال إشعار لطلب #{order.id}")
    
    def send_test_notification(self):
        """إرسال إشعار تجريبي"""
        subject = "🧪 إشعار تجريبي - NewShare"
        message = """
        هذا إشعار تجريبي من نظام NewShare.
        
        إذا وصلتك هذه الرسالة، فالنظام يعمل بشكل صحيح.
        
        شكراً لك!
        """
        
        try:
            send_mail(
                subject,
                message,
                settings.DEFAULT_FROM_EMAIL,
                ['admin@newshare.com'],  # إيميل تجريبي
                fail_silently=False,
            )
            print("✅ تم إرسال الإشعار التجريبي بنجاح")
        except Exception as e:
            print(f"❌ فشل في إرسال الإشعار التجريبي: {e}")
    
    def send_order_notification(self, order):
        """إرسال إشعار لطلب محدد"""
        subject = f"🛒 طلب جديد #{order.id} - NewShare"
        message = f"""
        تم استلام طلب جديد!
        
        تفاصيل الطلب:
        - رقم الطلب: #{order.id}
        - العميل: {order.customer_name}
        - رقم الهاتف: {order.phone_number}
        - العنوان: {order.address}
        - الإجمالي: {order.total_price} جنيه
        - التاريخ: {order.created_at.strftime('%Y-%m-%d %H:%M:%S')}
        
        يرجى مراجعة الطلب في لوحة الإدارة.
        """
        
        try:
            # إرسال للمديرين
            admin_users = AdminUser.objects.filter(is_admin=True)
            admin_emails = [admin.user.email for admin in admin_users if admin.user.email]
            
            if admin_emails:
                send_mail(
                    subject,
                    message,
                    settings.DEFAULT_FROM_EMAIL,
                    admin_emails,
                    fail_silently=False,
                )
                print(f"📧 تم إرسال إشعار لطلب #{order.id} إلى {len(admin_emails)} مدير")
            else:
                print(f"⚠️ لا توجد عناوين إيميل للمديرين")
                
        except Exception as e:
            print(f"❌ فشل في إرسال إشعار طلب #{order.id}: {e}")
