from rest_framework.permissions import BasePermission
from .models import Subscription

class HasActiveSubscription(BasePermission):
    def has_permission(self, request, view):
        try:
            sub = Subscription.objects.get(user=request.user)
            return sub.is_active
        except Subscription.DoesNotExist:
            return False
