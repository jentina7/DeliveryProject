from rest_framework import viewsets, generics
from rest_framework.filters import SearchFilter
from .models import *
from .serializers import *
from django_filters.rest_framework import DjangoFilterBackend
from .permissions import (CheckCreateStore, CheckOwnerStore, OwnerReadOnly, OwnerForReviews,
                          OwnerForOrders, ClientForReviews, CourierForOrders, UpdateOrderStatus, CourierForReviews)


class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer


class UserProfileSimpleViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSimpleSerializer


class UserProfileReviewViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileReviewSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class StoreListApiView(generics.ListAPIView):
    queryset = Store.objects.all()
    serializer_class = StoreListSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    search_fields = ["store_name"]
    filterset_fields = ["category"]


class StoreSimpleApiView(generics.ListAPIView):
    queryset = Store.objects.all()
    serializer_class = StoreSimpleSerializer


class StoreDetailApiView(generics.ListAPIView):
    queryset = Store.objects.all()
    serializer_class = StoreDetailSerializer
    permission_classes = [OwnerReadOnly]


class ContactInfoViewSet(viewsets.ModelViewSet):
    queryset = ContactInfo.objects.all()
    serializer_class = ContactInfoSerializer


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [OwnerReadOnly]


class ProductComboViewSet(viewsets.ModelViewSet):
    queryset = ProductCombo.objects.all()
    serializer_class = ProductComboSerializer


class CartItemViewSet(viewsets.ModelViewSet):
    queryset = CartItem.objects.all()
    serializer_class = CartItemSerializer


class CartViewSet(viewsets.ModelViewSet):
    queryset = Cart.objects.all()
    serializer_class = CartSerializer


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    # permission_classes = [StoreOwnerForOrders]
    permission_classes = [OwnerForOrders, CourierForOrders]


class CourierViewSet(viewsets.ModelViewSet):
    queryset = Courier.objects.all()
    serializer_class = CourierSerializer


class StoreReviewViewSet(viewsets.ModelViewSet):
    queryset = StoreReview.objects.all()
    serializer_class = StoreReviewSerializer
    permission_classes = [OwnerForReviews, ClientForReviews]


class CourierReviewViewSet(viewsets.ModelViewSet):
    queryset = CourierReview.objects.all()
    serializer_class = CourierReviewSerializer
    permission_classes = [ClientForReviews, UpdateOrderStatus, CourierForReviews]


class StoreCreateApiView(generics.CreateAPIView):
    serializer_class = StoreCreateSerializer
    permission_classes = [CheckCreateStore]


class StoreUpdateDeleteApiView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Store.objects.all()
    serializer_class = StoreCreateSerializer
    permission_classes = [CheckCreateStore, CheckOwnerStore]