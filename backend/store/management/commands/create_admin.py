from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from store.models import AdminUser


class Command(BaseCommand):
    help = 'إنشاء مدير جديد'

    def add_arguments(self, parser):
        parser.add_argument('--username', type=str, help='اسم المستخدم')
        parser.add_argument('--email', type=str, help='البريد الإلكتروني')
        parser.add_argument('--password', type=str, help='كلمة المرور')

    def handle(self, *args, **options):
        username = options['username'] or 'admin'
        email = options['email'] or 'admin@newshare.com'
        password = options['password'] or 'admin123'

        # إنشاء المستخدم
        user, created = User.objects.get_or_create(
            username=username,
            defaults={
                'email': email,
                'is_staff': True,
                'is_superuser': True
            }
        )
        
        if created:
            user.set_password(password)
            user.save()
            self.stdout.write(
                self.style.SUCCESS(f'تم إنشاء المستخدم {username} بنجاح')
            )
        else:
            self.stdout.write(
                self.style.WARNING(f'المستخدم {username} موجود بالفعل')
            )

        # إنشاء AdminUser
        admin_user, created = AdminUser.objects.get_or_create(
            user=user,
            defaults={'is_admin': True}
        )
        
        if created:
            self.stdout.write(
                self.style.SUCCESS(f'تم إنشاء مدير {username} بنجاح')
            )
        else:
            self.stdout.write(
                self.style.WARNING(f'المدير {username} موجود بالفعل')
            )
