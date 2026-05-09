from rest_framework import serializers
from .models import *

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = "__all__"


class UserProfileSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ["first_name", "last_name"]


class UserProfileReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ["first_name"]


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["category_name"]


class ContactInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactInfo
        fields = ["contact_info"]


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["product_name", "product_image", "price", "description"]


class ProductComboSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductCombo
        fields = ["combo_name", "combo_image", "price", "description"]


class StoreSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Store
        fields = ["store_name"]


class StoreReviewSerializer(serializers.ModelSerializer):
    created_date = serializers.DateTimeField(format="%d-%m-%Y %H:%M")
    client = UserProfileReviewSerializer()
    store = StoreSimpleSerializer()
    class Meta:
        model = StoreReview
        fields = ["client", "store", "comment", "rating", "created_date"]


class CourierReviewSerializer(serializers.ModelSerializer):
    created_date = serializers.DateTimeField(format="%d-%m-%Y %H:%M")
    client = UserProfileReviewSerializer()
    courier = UserProfileSimpleSerializer()
    class Meta:
        model = CourierReview
        fields = ["client", "courier", "rating", "created_date"]


class StoreListSerializer(serializers.ModelSerializer):
    category = CategorySerializer()
    avr_rating = serializers.SerializerMethodField()
    count_people = serializers.SerializerMethodField()
    count_good_grade = serializers.SerializerMethodField()
    class Meta:
        model = Store
        fields = ["id", "store_name", "store_image", "category", "avr_rating", "count_people", "count_good_grade"]

    def get_avr_rating(self, obj):
        return obj.get_avr_rating()

    def get_count_people(self, obj):
        return obj.get_count_people()

    def get_count_good_grade(self, obj):
        return obj.get_count_good_grade()


class StoreDetailSerializer(serializers.ModelSerializer):
    category = CategorySerializer()
    products = ProductSerializer(many= True, read_only= True)
    product_combo = ProductComboSerializer(many=True, read_only=True)
    contacts = ContactInfoSerializer(many=True, read_only=True)
    store_review = StoreReviewSerializer(many=True, read_only=True)
    class Meta:
        model = Store
        fields = ["id", "store_name", "store_image", "category", "description", "address",
                  "owner", "contacts", "products", "product_combo", "store_review"]


class StoreCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Store
        fields = ["store_name", "store_image", "category", "address", "description", "owner"]


class CartItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = '__all__'


class CartSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cart
        fields = '__all__'


class OrderSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(format="%d-%m-%Y %H:%M")
    class Meta:
        model = Order
        fields = '__all__'


class CourierSerializer(serializers.ModelSerializer):
    user = UserProfileSimpleSerializer()
    current_orders = OrderSerializer(many=True, read_only=True)
    class Meta:
        model = Courier
        fields = ["user", "current_orders", "status_courier"]
