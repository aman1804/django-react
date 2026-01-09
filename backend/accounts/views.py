from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from subscriptions.models import Subscription
from .serializers import UserSerializer
from rest_framework.generics import ListCreateAPIView
from .models import User
from .permissions import IsAdmin,IsAdminOrSuperAdmin
from .permissions import CanCreateUser
from rest_framework.permissions import IsAuthenticated
from rest_framework.generics import RetrieveAPIView, ListAPIView, UpdateAPIView

class AdminUserListView(ListAPIView):
    queryset = User.objects.filter(role__in=["ADMIN", "SUB_ADMIN", "USER"])
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated, IsAdminOrSuperAdmin]

class AdminUserDetailView(RetrieveAPIView):
    queryset = User.objects.filter(role__in=["ADMIN", "SUB_ADMIN", "USER"])
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated, IsAdminOrSuperAdmin]
    
class AdminUserUpdateView(UpdateAPIView):
    queryset = User.objects.filter(role__in=["ADMIN", "SUB_ADMIN", "USER"])
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated, IsAdminOrSuperAdmin]

class LoginView(APIView):
    def post(self, request):
        user = authenticate(
            username=request.data.get('username'),
            password=request.data.get('password')
        )

        if not user:
            return Response({'error': 'Invalid credentials'}, status=401)

        subscription = Subscription.objects.filter(user=user, is_active=True).first()

        refresh = RefreshToken.for_user(user)

        return Response({
            'token': str(refresh.access_token),
            'user': UserSerializer(user).data,
            'subscription': {
                'active': bool(subscription),
                'plan': subscription.plan_name if subscription else None
            }
        })
class AdminUserListCreate(ListCreateAPIView):
    queryset = User.objects.filter(role__in=['ADMIN', 'SUB_ADMIN', 'USER'])
    serializer_class = UserSerializer
    permission_classes = [IsAdmin]
    
class CreateUserView(APIView):
    permission_classes = [IsAuthenticated, CanCreateUser]

    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            User.objects.create_user(
                username=serializer.validated_data["username"],
                email=serializer.validated_data.get("email"),
                password=request.data.get("password"),
                role=serializer.validated_data["role"]
            )
            return Response({"message": "User created"}, status=201)
        return Response(serializer.errors, status=400)
    
