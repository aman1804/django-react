from rest_framework.permissions import BasePermission

class IsAdminOrSuperAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.role in ["SUPER_ADMIN", "ADMIN"]

class IsSuperAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'SUPER_ADMIN'

class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.role in ['SUPER_ADMIN', 'ADMIN']
    

class CanCreateUser(BasePermission):
    def has_permission(self, request, view):
        role = request.user.role
        new_role = request.data.get("role")

        if role == "SUPER_ADMIN" and new_role in ["ADMIN", "SUB_ADMIN"]:
            return True
        if role == "ADMIN" and new_role in ["SUB_ADMIN", "USER"]:
            return True
        return False