import django_filters
from .models import Product, Order


class ProductFilter(django_filters.FilterSet):
    """
    فلتر للمنتجات
    """
    name = django_filters.CharFilter(lookup_expr='icontains', label='اسم المنتج')
    category = django_filters.CharFilter(lookup_expr='icontains', label='الفئة')
    price_min = django_filters.NumberFilter(field_name='price', lookup_expr='gte', label='الحد الأدنى للسعر')
    price_max = django_filters.NumberFilter(field_name='price', lookup_expr='lte', label='الحد الأقصى للسعر')
    is_active = django_filters.BooleanFilter(label='نشط')
    
    class Meta:
        model = Product
        fields = ['name', 'category', 'price_min', 'price_max', 'is_active']


class OrderFilter(django_filters.FilterSet):
    """
    فلتر للطلبات
    """
    customer_name = django_filters.CharFilter(lookup_expr='icontains', label='اسم العميل')
    phone_number = django_filters.CharFilter(lookup_expr='icontains', label='رقم الهاتف')
    status = django_filters.ChoiceFilter(choices=Order.STATUS_CHOICES, label='الحالة')
    date_from = django_filters.DateFilter(field_name='created_at', lookup_expr='gte', label='من تاريخ')
    date_to = django_filters.DateFilter(field_name='created_at', lookup_expr='lte', label='إلى تاريخ')
    
    class Meta:
        model = Order
        fields = ['customer_name', 'phone_number', 'status', 'date_from', 'date_to']
