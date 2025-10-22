# NewShare Backend - متجر الملابس الإلكتروني

Backend API لمتجر الملابس الإلكتروني NewShare باستخدام Django REST Framework.

## الميزات

- ✅ إدارة المنتجات (إضافة، تعديل، حذف، عرض)
- ✅ نظام الطلبات الكامل
- ✅ نظام المصادقة للمديرين
- ✅ API شامل للواجهة الأمامية
- ✅ دعم البحث والفلترة
- ✅ إحصائيات للمديرين
- ✅ دعم CORS للواجهة الأمامية

## التقنيات المستخدمة

- **Django 4.2.7** - إطار العمل الأساسي
- **Django REST Framework** - لبناء API
- **Django CORS Headers** - لدعم CORS
- **Django Filter** - للفلترة والبحث
- **SQLite** - قاعدة البيانات (يمكن تغييرها)

## التثبيت والتشغيل

### 1. إنشاء بيئة افتراضية

```bash
# إنشاء بيئة افتراضية
python -m venv venv

# تفعيل البيئة الافتراضية
# على Windows:
venv\Scripts\activate
# على Linux/Mac:
source venv/bin/activate
```

### 2. تثبيت المتطلبات

```bash
cd backend
pip install -r requirements.txt
```

### 3. إعداد قاعدة البيانات

```bash
# إنشاء ملفات الهجرة
python manage.py makemigrations

# تطبيق الهجرات
python manage.py migrate

# إنشاء مدير جديد
python manage.py create_admin --username admin --password admin123

# إضافة بيانات تجريبية (اختياري)
python manage.py seed_data
```

### 4. تشغيل الخادم

```bash
python manage.py runserver
```

الخادم سيعمل على: `http://localhost:8000`

## API Endpoints

### المنتجات

- `GET /api/products/` - عرض جميع المنتجات
- `POST /api/products/` - إضافة منتج جديد (يتطلب مصادقة)
- `GET /api/products/{id}/` - عرض منتج محدد
- `PUT /api/products/{id}/` - تحديث منتج (يتطلب مصادقة)
- `DELETE /api/products/{id}/` - حذف منتج (يتطلب مصادقة)
- `GET /api/products/search/?q=search_term` - البحث في المنتجات

### الطلبات

- `GET /api/orders/` - عرض جميع الطلبات (يتطلب مصادقة)
- `POST /api/orders/` - إنشاء طلب جديد
- `GET /api/orders/{id}/` - عرض طلب محدد (يتطلب مصادقة)
- `PUT /api/orders/{id}/` - تحديث طلب (يتطلب مصادقة)

### المصادقة

- `POST /api/auth/login/` - تسجيل الدخول
- `POST /api/auth/logout/` - تسجيل الخروج (يتطلب مصادقة)

### إدارة المديرين

- `GET /api/admin/stats/` - إحصائيات عامة (يتطلب مصادقة)
- `GET /api/admin/recent-orders/` - الطلبات الأخيرة (يتطلب مصادقة)

## أمثلة على الاستخدام

### تسجيل الدخول

```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'
```

### إضافة منتج جديد

```bash
curl -X POST http://localhost:8000/api/products/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -d '{
    "name": "قميص جديد",
    "description": "وصف المنتج",
    "price": 150.00,
    "image": "https://example.com/image.jpg",
    "category": "قمصان",
    "sizes": ["S", "M", "L", "XL"]
  }'
```

### إنشاء طلب جديد

```bash
curl -X POST http://localhost:8000/api/orders/ \
  -H "Content-Type: application/json" \
  -d '{
    "customer_name": "أحمد محمد",
    "phone_number": "01234567890",
    "address": "القاهرة، مصر",
    "total_price": 300.00,
    "items": [
      {
        "product_name": "قميص أزرق",
        "product_price": 150.00,
        "product_image": "https://example.com/image.jpg",
        "size": "L",
        "quantity": 2
      }
    ]
  }'
```

## إعدادات الإنتاج

للاستخدام في الإنتاج، قم بتعديل الملفات التالية:

### 1. إعدادات قاعدة البيانات

في `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_db_name',
        'USER': 'your_db_user',
        'PASSWORD': 'your_db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### 2. متغيرات البيئة

أنشئ ملف `.env`:

```
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

### 3. ملفات ثابتة

```bash
python manage.py collectstatic
```

## هيكل المشروع

```
backend/
├── manage.py
├── requirements.txt
├── newshare_backend/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── store/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── serializers.py
    ├── urls.py
    ├── views.py
    └── management/
        └── commands/
            ├── create_admin.py
            └── seed_data.py
```

## المساهمة

1. Fork المشروع
2. أنشئ branch جديد (`git checkout -b feature/amazing-feature`)
3. Commit التغييرات (`git commit -m 'Add amazing feature'`)
4. Push إلى Branch (`git push origin feature/amazing-feature`)
5. افتح Pull Request

## الترخيص

هذا المشروع مرخص تحت رخصة MIT - راجع ملف [LICENSE](LICENSE) للتفاصيل.

## الدعم

إذا واجهت أي مشاكل أو لديك أسئلة، يرجى فتح issue جديد في GitHub.
