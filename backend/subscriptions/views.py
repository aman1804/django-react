from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from accounts.permissions import IsAdminOrSuperAdmin
from .models import Subscription
from accounts.models import User
from rest_framework import status
from django.db import transaction
from rest_framework.generics import ListAPIView
from .serializers import SubscriptionSerializer

class SubscriptionListView(ListAPIView):
    queryset = Subscription.objects.all()
    serializer_class = SubscriptionSerializer
    permission_classes = [IsAuthenticated, IsAdminOrSuperAdmin]


class CreateSubscriptionView(APIView):
    def post(self, request):
        user_id = request.data.get("user")
        plan_name = request.data.get("plan_name")
        start_date = request.data.get("start_date")
        end_date = request.data.get("end_date")

        user = User.objects.get(id=user_id)

        with transaction.atomic():
            # 🔴 Deactivate existing active subscription
            Subscription.objects.filter(
                user=user,
                is_active=True
            ).update(is_active=False)

            # 🟢 Create new active subscription
            subscription = Subscription.objects.create(
                user=user,
                plan_name=plan_name,
                start_date=start_date,
                end_date=end_date,
                is_active=True
            )

        return Response(
            {"message": "Subscription created successfully"},
            status=status.HTTP_201_CREATED
        )
