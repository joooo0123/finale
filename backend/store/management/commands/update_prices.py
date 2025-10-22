from django.core.management.base import BaseCommand
from store.models import Product


class Command(BaseCommand):
    help = 'تحديث أسعار المنتجات'

    def add_arguments(self, parser):
        parser.add_argument('--category', type=str, help='فئة المنتجات المراد تحديثها')
        parser.add_argument('--increase', type=float, help='نسبة الزيادة (مثال: 0.1 لزيادة 10%)')
        parser.add_argument('--decrease', type=float, help='نسبة النقصان (مثال: 0.1 لنقصان 10%)')
        parser.add_argument('--fixed-amount', type=float, help='مبلغ ثابت للزيادة أو النقصان')
        parser.add_argument('--dry-run', action='store_true', help='عرض التغييرات دون تطبيقها')

    def handle(self, *args, **options):
        category = options.get('category')
        increase = options.get('increase')
        decrease = options.get('decrease')
        fixed_amount = options.get('fixed_amount')
        dry_run = options.get('dry_run')
        
        if not any([increase, decrease, fixed_amount]):
            print("❌ يجب تحديد نسبة أو مبلغ للتحديث")
            return
        
        if sum([bool(increase), bool(decrease), bool(fixed_amount)]) > 1:
            print("❌ لا يمكن استخدام أكثر من خيار واحد في نفس الوقت")
            return
        
        # فلترة المنتجات
        products = Product.objects.all()
        if category:
            products = products.filter(category__icontains=category)
            print(f"🔍 فلترة حسب الفئة: {category}")
        
        if dry_run:
            print("🔍 عرض التغييرات المقترحة:")
            print("=" * 60)
        
        updated_count = 0
        total_old_price = 0
        total_new_price = 0
        
        for product in products:
            old_price = float(product.price)
            new_price = old_price
            
            if increase:
                new_price = old_price * (1 + increase)
            elif decrease:
                new_price = old_price * (1 - decrease)
            elif fixed_amount:
                new_price = old_price + fixed_amount
            
            # التأكد من أن السعر الجديد موجب
            if new_price <= 0:
                new_price = 0.01
            
            if dry_run:
                print(f"📦 {product.name}")
                print(f"   السعر القديم: {old_price:.2f} جنيه")
                print(f"   السعر الجديد: {new_price:.2f} جنيه")
                print(f"   الفرق: {new_price - old_price:+.2f} جنيه")
                print("-" * 40)
            else:
                product.price = new_price
                product.save()
                print(f"✅ تم تحديث {product.name}: {old_price:.2f} → {new_price:.2f} جنيه")
            
            updated_count += 1
            total_old_price += old_price
            total_new_price += new_price
        
        if dry_run:
            print(f"\n📊 ملخص التغييرات المقترحة:")
            print(f"   عدد المنتجات: {updated_count}")
            print(f"   إجمالي السعر القديم: {total_old_price:.2f} جنيه")
            print(f"   إجمالي السعر الجديد: {total_new_price:.2f} جنيه")
            print(f"   الفرق الإجمالي: {total_new_price - total_old_price:+.2f} جنيه")
            print("\n💡 استخدم --dry-run=false لتطبيق التغييرات")
        else:
            print(f"\n✅ تم تحديث {updated_count} منتج بنجاح!")
            print(f"📊 إجمالي الفرق: {total_new_price - total_old_price:+.2f} جنيه")
