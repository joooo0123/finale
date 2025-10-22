from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import AdminUser


@receiver(post_save, sender=User)
def create_admin_user(sender, instance, created, **kwargs):
    """
    إنشاء AdminUser تلقائياً عند إنشاء مستخدم جديد
    """
    if created:
        AdminUser.objects.get_or_create(
            user=instance,
            defaults={'is_admin': False}
        )


@receiver(post_save, sender=AdminUser)
def update_user_permissions(sender, instance, created, **kwargs):
    """
    تحديث صلاحيات المستخدم بناءً على حالة AdminUser
    """
    if instance.is_admin:
        instance.user.is_staff = True
        instance.user.is_superuser = True
    else:
        instance.user.is_staff = False
        instance.user.is_superuser = False
    
    instance.user.save()
