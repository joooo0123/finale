from django.core.mail import send_mail
from django.conf import settings
from .models import Order


def send_order_confirmation_email(order):
    """
    إرسال إيميل تأكيد الطلب للعميل
    """
    subject = f'تأكيد الطلب #{order.id} - NewShare'
    message = f'''
    مرحباً {order.customer_name},
    
    تم استلام طلبك بنجاح!
    
    تفاصيل الطلب:
    - رقم الطلب: #{order.id}
    - الإجمالي: {order.total_price} جنيه
    - العنوان: {order.address}
    - رقم الهاتف: {order.phone_number}
    
    سنتواصل معك قريباً لتأكيد الطلب.
    
    شكراً لاختيارك NewShare!
    '''
    
    try:
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [order.customer_name],  # في الواقع يجب أن يكون إيميل العميل
            fail_silently=False,
        )
        return True
    except Exception as e:
        print(f"Error sending email: {e}")
        return False


def send_admin_notification(order):
    """
    إرسال إشعار للمدير عند وصول طلب جديد
    """
    subject = f'طلب جديد #{order.id} - NewShare'
    message = f'''
    تم استلام طلب جديد!
    
    تفاصيل الطلب:
    - رقم الطلب: #{order.id}
    - العميل: {order.customer_name}
    - الإجمالي: {order.total_price} جنيه
    - العنوان: {order.address}
    - رقم الهاتف: {order.phone_number}
    
    يرجى مراجعة الطلب في لوحة الإدارة.
    '''
    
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
        return True
    except Exception as e:
        print(f"Error sending admin notification: {e}")
        return False


def calculate_order_total(items):
    """
    حساب إجمالي الطلب
    """
    total = 0
    for item in items:
        total += float(item.get('product_price', 0)) * int(item.get('quantity', 1))
    return total


def format_phone_number(phone):
    """
    تنسيق رقم الهاتف
    """
    # إزالة المسافات والرموز
    phone = phone.replace(' ', '').replace('-', '').replace('(', '').replace(')', '')
    
    # إضافة رمز البلد إذا لم يكن موجود
    if not phone.startswith('+20') and not phone.startswith('20'):
        if phone.startswith('0'):
            phone = '+2' + phone
        else:
            phone = '+20' + phone
    
    return phone


def validate_order_data(data):
    """
    التحقق من صحة بيانات الطلب
    """
    errors = []
    
    # التحقق من الحقول المطلوبة
    required_fields = ['customer_name', 'phone_number', 'address', 'items']
    for field in required_fields:
        if not data.get(field):
            errors.append(f'{field} is required')
    
    # التحقق من العناصر
    if data.get('items'):
        for i, item in enumerate(data['items']):
            item_required_fields = ['product_name', 'product_price', 'size', 'quantity']
            for field in item_required_fields:
                if not item.get(field):
                    errors.append(f'Item {i+1}: {field} is required')
    
    return errors
