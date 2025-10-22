from django import forms
from .models import Product, Order


class ProductForm(forms.ModelForm):
    """
    نموذج لإدارة المنتجات
    """
    
    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'image', 'category', 'sizes', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'image': forms.URLInput(attrs={'class': 'form-control'}),
            'category': forms.TextInput(attrs={'class': 'form-control'}),
            'sizes': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'S, M, L, XL'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'})
        }
        labels = {
            'name': 'اسم المنتج',
            'description': 'الوصف',
            'price': 'السعر',
            'image': 'رابط الصورة',
            'category': 'الفئة',
            'sizes': 'المقاسات',
            'is_active': 'نشط'
        }


class OrderForm(forms.ModelForm):
    """
    نموذج لإدارة الطلبات
    """
    
    class Meta:
        model = Order
        fields = ['customer_name', 'phone_number', 'address', 'status', 'notes']
        widgets = {
            'customer_name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2})
        }
        labels = {
            'customer_name': 'اسم العميل',
            'phone_number': 'رقم الهاتف',
            'address': 'العنوان',
            'status': 'الحالة',
            'notes': 'ملاحظات'
        }


class OrderSearchForm(forms.Form):
    """
    نموذج للبحث في الطلبات
    """
    customer_name = forms.CharField(
        max_length=200,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'اسم العميل'})
    )
    phone_number = forms.CharField(
        max_length=20,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'رقم الهاتف'})
    )
    status = forms.ChoiceField(
        choices=[('', 'جميع الحالات')] + Order.STATUS_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    date_from = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'})
    )
    date_to = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'})
    )
