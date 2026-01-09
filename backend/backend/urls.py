"""
URL configuration for backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from accounts.views import LoginView, AdminUserListCreate, AdminUserListView, AdminUserDetailView, AdminUserUpdateView, CreateUserView
from subscriptions.views import CreateSubscriptionView, SubscriptionListView

urlpatterns = [
    path('admin/', admin.site.urls),
    # path('api/login/', LoginView.as_view()),
    # path('api/admin/users/', AdminUserListCreate.as_view()),
    path("api/login/", LoginView.as_view()),

    path("api/users/create/", CreateUserView.as_view()),
    path("api/admin/users/", AdminUserListView.as_view()),
    path("api/admin/users/<int:pk>/", AdminUserDetailView.as_view()),
    path("api/admin/users/<int:pk>/edit/", AdminUserUpdateView.as_view()),

    path("api/subscriptions/create/", CreateSubscriptionView.as_view()),
    path("api/subscriptions/", SubscriptionListView.as_view()),
]
