# 🚀 Quick Start Guide - NewShare Backend

## التشغيل السريع

### الطريقة الأولى: استخدام ملف التشغيل التلقائي

```bash
# على Windows
python start_server.py

# أو
run_server.bat

# على Linux/Mac
python3 start_server.py

# أو
chmod +x run_server.sh
./run_server.sh
```

### الطريقة الثانية: التشغيل اليدوي

```bash
# 1. إنشاء بيئة افتراضية
python -m venv venv

# 2. تفعيل البيئة الافتراضية
# على Windows:
venv\Scripts\activate
# على Linux/Mac:
source venv/bin/activate

# 3. تثبيت المتطلبات
pip install -r requirements.txt

# 4. إعداد قاعدة البيانات
python manage.py makemigrations
python manage.py migrate

# 5. إنشاء مدير
python manage.py create_admin --username admin --password admin123

# 6. إضافة بيانات تجريبية
python manage.py seed_data

# 7. تشغيل الخادم
python manage.py runserver
```

## 🔗 الروابط المهمة

- **الموقع الرئيسي**: http://localhost:8000
- **لوحة الإدارة**: http://localhost:8000/admin
- **API**: http://localhost:8000/api/
- **وثائق API**: http://localhost:8000/api/

## 🔑 بيانات الدخول

- **اسم المستخدم**: admin
- **كلمة المرور**: admin123

## 📋 اختبار API

```bash
# تشغيل اختبار API
python test_api.py
```

## 🐳 استخدام Docker

```bash
# بناء وتشغيل باستخدام Docker Compose
docker-compose up --build
```

## 📱 ربط الواجهة الأمامية

تأكد من أن الواجهة الأمامية تستخدم الرابط الصحيح:

```javascript
// في ملف app.js
API_URL: 'http://localhost:8000/api'
```

## 🛠️ استكشاف الأخطاء

### مشكلة في تثبيت المتطلبات
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### مشكلة في قاعدة البيانات
```bash
python manage.py makemigrations
python manage.py migrate
```

### مشكلة في CORS
تأكد من أن `CORS_ALLOW_ALL_ORIGINS = True` في settings.py

## 📞 الدعم

إذا واجهت أي مشاكل، تحقق من:
1. أن Python 3.8+ مثبت
2. أن البيئة الافتراضية مفعلة
3. أن جميع المتطلبات مثبتة
4. أن قاعدة البيانات محدثة
