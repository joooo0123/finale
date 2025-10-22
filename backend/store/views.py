from rest_framework import generics, status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.db.models import Q
from .models import Product, Order, OrderItem, AdminUser
from .serializers import (
    ProductSerializer, OrderSerializer, OrderCreateSerializer, 
    UserSerializer, AdminUserSerializer, LoginSerializer, LoginResponseSerializer
)


class ProductListCreateView(generics.ListCreateAPIView):
    queryset = Product.objects.filter(is_active=True)
    serializer_class = ProductSerializer
    permission_classes = [permissions.AllowAny]
    
    def get_permissions(self):
        if self.request.method == 'POST':
            return [permissions.IsAuthenticated()]
        return [permissions.AllowAny()]


class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    
    def get_permissions(self):
        if self.request.method in ['PUT', 'PATCH', 'DELETE']:
            return [permissions.IsAuthenticated()]
        return [permissions.AllowAny()]


class OrderListCreateView(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    permission_classes = [permissions.AllowAny]
    
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return OrderCreateSerializer
        return OrderSerializer
    
    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.IsAuthenticated()]
        return [permissions.AllowAny()]


class OrderDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]


@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def login_view(request):
    serializer = LoginSerializer(data=request.data)
    if serializer.is_valid():
        username = serializer.validated_data['username']
        password = serializer.validated_data['password']
        
        user = authenticate(username=username, password=password)
        if user:
            # Check if user is admin
            try:
                admin_user = AdminUser.objects.get(user=user)
                if admin_user.is_admin:
                    token, created = Token.objects.get_or_create(user=user)
                    user_serializer = UserSerializer(user)
                    return Response({
                        'token': token.key,
                        'user': user_serializer.data
                    })
                else:
                    return Response({'message': 'ليس لديك صلاحية للدخول'}, status=status.HTTP_403_FORBIDDEN)
            except AdminUser.DoesNotExist:
                return Response({'message': 'ليس لديك صلاحية للدخول'}, status=status.HTTP_403_FORBIDDEN)
        else:
            return Response({'message': 'بيانات الدخول غير صحيحة'}, status=status.HTTP_401_UNAUTHORIZED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def logout_view(request):
    try:
        request.user.auth_token.delete()
        return Response({'message': 'تم تسجيل الخروج بنجاح'})
    except:
        return Response({'message': 'خطأ في تسجيل الخروج'}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def admin_stats_view(request):
    """إحصائيات للمدير"""
    total_products = Product.objects.count()
    active_products = Product.objects.filter(is_active=True).count()
    total_orders = Order.objects.count()
    pending_orders = Order.objects.filter(status='pending').count()
    
    return Response({
        'total_products': total_products,
        'active_products': active_products,
        'total_orders': total_orders,
        'pending_orders': pending_orders
    })


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def recent_orders_view(request):
    """الطلبات الأخيرة"""
    orders = Order.objects.all().order_by('-created_at')[:10]
    serializer = OrderSerializer(orders, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def search_products_view(request):
    """البحث في المنتجات"""
    query = request.GET.get('q', '')
    category = request.GET.get('category', '')
    
    products = Product.objects.filter(is_active=True)
    
    if query:
        products = products.filter(
            Q(name__icontains=query) | 
            Q(description__icontains=query) |
            Q(category__icontains=query)
        )
    
    if category:
        products = products.filter(category__icontains=category)
    
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)
