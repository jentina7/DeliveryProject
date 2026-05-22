from django.urls import path, include
from rest_framework import routers
from .views import *

router = routers.SimpleRouter()
router.register(r'category', CategoryViewSet, basename='category_list')
router.register(r'cart', CartViewSet, basename='cart_list')
router.register(r'cart_item', CartItemViewSet, basename='cart_item_list')
router.register(r'orders', OrderViewSet, basename='order_list')
router.register(r'courier', CourierViewSet, basename='courier_list')
router.register(r'store_create', StoreCreateViewSet, basename='store_create')


urlpatterns = [
    path('', include(router.urls)),
    path("store/", StoreListApiView.as_view(), name= "store_list"),
    path("store/<int:pk>/", StoreDetailApiView.as_view(), name= "store_detail"),
    path("store/create/", StoreCreateApiView.as_view(), name = "store_create"),
    path("store/edit/<int:pk>/", StoreUpdateDeleteApiView.as_view(), name = "store_edit"),
    path("user/", UserProfileListAPIView.as_view(), name="user_list"),
    path("user/<int:pk>", UserProfileDetailAPIView.as_view(), name="user_detail"),
    path("courier_review/create/", CourierReviewAPIView.as_view(), name="courier_review_create"),
    path("store_review/create/", StoreReviewAPIView.as_view(), name="store_review_create"),
    path("order_status/", OrderListAPIView.as_view(), name="order_list"),
    path("order_status/<int:pk>", OrderDetailAPIView.as_view(), name="order_detail"),
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", LoginView.as_view(), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),

]
