from rest_framework import permissions


class IsAdminUser(permissions.BasePermission):
    """
    صلاحية للتحقق من أن المستخدم مدير
    """
    
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        
        try:
            from .models import AdminUser
            admin_user = AdminUser.objects.get(user=request.user)
            return admin_user.is_admin
        except:
            return False


class IsOwnerOrAdmin(permissions.BasePermission):
    """
    صلاحية للتحقق من أن المستخدم هو المالك أو مدير
    """
    
    def has_object_permission(self, request, view, obj):
        # المديرون يمكنهم الوصول لكل شيء
        if request.user.is_authenticated:
            try:
                from .models import AdminUser
                admin_user = AdminUser.objects.get(user=request.user)
                if admin_user.is_admin:
                    return True
            except:
                pass
        
        # المالك يمكنه الوصول لموارده
        return obj.user == request.user


class ReadOnlyOrAdmin(permissions.BasePermission):
    """
    صلاحية للقراءة فقط أو للمديرين
    """
    
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        
        if not request.user.is_authenticated:
            return False
        
        try:
            from .models import AdminUser
            admin_user = AdminUser.objects.get(user=request.user)
            return admin_user.is_admin
        except:
            return False
