# 📚 NewShare API Documentation

## نظرة عامة

NewShare API هو backend شامل لمتجر الملابس الإلكتروني، مبني باستخدام Django REST Framework.

## 🔗 Base URL
```
http://localhost:8000/api/
```

## 🔐 المصادقة

### تسجيل الدخول
```http
POST /api/auth/login/
Content-Type: application/json

{
    "username": "admin",
    "password": "admin123"
}
```

**الاستجابة:**
```json
{
    "token": "your-token-here",
    "user": {
        "id": 1,
        "username": "admin",
        "email": "admin@newshare.com",
        "first_name": "",
        "last_name": ""
    }
}
```

### تسجيل الخروج
```http
POST /api/auth/logout/
Authorization: Token your-token-here
```

## 🛍️ المنتجات

### عرض جميع المنتجات
```http
GET /api/products/
```

**الاستجابة:**
```json
[
    {
        "id": 1,
        "name": "قميص قطني أزرق",
        "description": "قميص قطني مريح ومناسب للاستخدام اليومي",
        "price": "150.00",
        "image": "https://images.unsplash.com/photo-1596755094514-f87e34085b2c?w=500",
        "category": "قمصان",
        "sizes": ["S", "M", "L", "XL"],
        "is_active": true,
        "created_at": "2024-01-01T00:00:00Z",
        "updated_at": "2024-01-01T00:00:00Z"
    }
]
```

### عرض منتج محدد
```http
GET /api/products/{id}/
```

### إضافة منتج جديد
```http
POST /api/products/
Authorization: Token your-token-here
Content-Type: application/json

{
    "name": "قميص جديد",
    "description": "وصف المنتج",
    "price": 150.00,
    "image": "https://example.com/image.jpg",
    "category": "قمصان",
    "sizes": ["S", "M", "L", "XL"]
}
```

### تحديث منتج
```http
PUT /api/products/{id}/
Authorization: Token your-token-here
Content-Type: application/json

{
    "name": "قميص محدث",
    "description": "وصف محدث",
    "price": 200.00,
    "image": "https://example.com/new-image.jpg",
    "category": "قمصان",
    "sizes": ["S", "M", "L", "XL", "XXL"]
}
```

### حذف منتج
```http
DELETE /api/products/{id}/
Authorization: Token your-token-here
```

### البحث في المنتجات
```http
GET /api/products/search/?q=قميص&category=قمصان
```

## 🛒 الطلبات

### عرض جميع الطلبات
```http
GET /api/orders/
Authorization: Token your-token-here
```

### عرض طلب محدد
```http
GET /api/orders/{id}/
Authorization: Token your-token-here
```

### إنشاء طلب جديد
```http
POST /api/orders/
Content-Type: application/json

{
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
}
```

### تحديث حالة الطلب
```http
PUT /api/orders/{id}/
Authorization: Token your-token-here
Content-Type: application/json

{
    "status": "confirmed",
    "notes": "تم تأكيد الطلب"
}
```

## 📊 إدارة المديرين

### إحصائيات عامة
```http
GET /api/admin/stats/
Authorization: Token your-token-here
```

**الاستجابة:**
```json
{
    "total_products": 10,
    "active_products": 8,
    "total_orders": 25,
    "pending_orders": 5
}
```

### الطلبات الأخيرة
```http
GET /api/admin/recent-orders/
Authorization: Token your-token-here
```

## 🔍 الفلترة والبحث

### البحث في المنتجات
```http
GET /api/products/search/?q=قميص
GET /api/products/search/?category=قمصان
GET /api/products/search/?q=أزرق&category=قمصان
```

### فلترة الطلبات
```http
GET /api/orders/?status=pending
GET /api/orders/?customer_name=أحمد
```

## 📝 رموز الحالة

- `200` - نجح الطلب
- `201` - تم إنشاء العنصر بنجاح
- `400` - بيانات غير صحيحة
- `401` - غير مصرح
- `403` - ممنوع
- `404` - غير موجود
- `500` - خطأ في الخادم

## 🚨 معالجة الأخطاء

### خطأ في المصادقة
```json
{
    "message": "بيانات الدخول غير صحيحة"
}
```

### خطأ في الصلاحيات
```json
{
    "message": "ليس لديك صلاحية للدخول"
}
```

### خطأ في البيانات
```json
{
    "name": ["هذا الحقل مطلوب"],
    "price": ["يجب أن يكون رقم صحيح"]
}
```

## 🧪 اختبار API

```bash
# تشغيل اختبار API
python test_api.py

# أو استخدام curl
curl -X GET http://localhost:8000/api/products/
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'
```

## 📱 استخدام مع الواجهة الأمامية

```javascript
// مثال على استخدام API في JavaScript
const API_URL = 'http://localhost:8000/api';

// جلب المنتجات
fetch(`${API_URL}/products/`)
  .then(response => response.json())
  .then(products => console.log(products));

// تسجيل الدخول
fetch(`${API_URL}/auth/login/`, {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    username: 'admin',
    password: 'admin123'
  })
})
.then(response => response.json())
.then(data => {
  localStorage.setItem('token', data.token);
});
```

## 🔧 إعدادات CORS

للاستخدام مع الواجهة الأمامية، تأكد من إعدادات CORS:

```python
# في settings.py
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://localhost:8080",
    "http://127.0.0.1:8080",
]

# للبيئة التطويرية
CORS_ALLOW_ALL_ORIGINS = True
```
