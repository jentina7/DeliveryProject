from rest_framework import serializers
from .models import *
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
# from .utils import translate_text
# from deep_translator import GoogleTranslator


# def translate_text(text, lang):
#     return GoogleTranslator(
#         source='auto',
#         target=lang
#     ).translate(text)


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ("first_name", "last_name", "username", "email", "password", "phone_number")
        extra_kwargs = {"password": {"write_only": True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user

    # def to_representation(self, instance):
    #     refresh = RefreshToken.for_user(instance)
    #     return {
    #         "user": {
    #             "username": instance.username,
    #             "email": instance.email,
    #         },
    #         'access': str(refresh.access_token),
    #         "refresh": str(refresh),
    #     }


class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            "user": {
                "username": instance.username,
                "email": instance.email,
            },
            'access': str(refresh.access_token),
            "refresh": str(refresh),
        }


class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()

    def validate(self, data):
        self.token = data['refresh']
        return data

    def save(self, **kwargs):
        try:
            token = RefreshToken(self.token)
            token.blacklist()
        except Exception as e:
            raise serializers.ValidationError({'detail': 'Недействительный или уже отозванный токен'})


class UserProfileDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = "__all__"


class UserProfileListSerializer(serializers.ModelSerializer):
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


class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = ["address"]


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["product_name", "product_image", "price", "description"]


class StoreMenuListSerializer(serializers.ModelSerializer):
    class Meta:
        model = StoreMenu
        fields = ["menu_name", "menu_image", ]


class StoreMenuDetailSerializer(serializers.ModelSerializer):
    menu_products = ProductSerializer(many=True, read_only=True)
    class Meta:
        model = StoreMenu
        fields = ['id', "menu_name", "menu_image", 'menu_products']


class StoreSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Store
        fields = ["store_name"]


class StoreReviewSerializer(serializers.ModelSerializer):
    created_date = serializers.DateTimeField(format="%d-%m-%Y %H:%M")
    client = UserProfileReviewSerializer(read_only=True)
    store = StoreSimpleSerializer(read_only=True)
    class Meta:
        model = StoreReview
        fields = ["client", "store", "comment", "rating", 'created_date']

    # def create(self, validated_data):
    #
    #     comment = validated_data.get('comment')
    #
    #     if comment:
    #         validated_data['comment_en'] = translate_text(comment, 'en')
    #         validated_data['comment_ru'] = translate_text(comment, 'ru')
    #         validated_data['comment_ko'] = translate_text(comment, 'ko')
    #
    #     return super().create(validated_data)


class CourierReviewSerializer(serializers.ModelSerializer):
    created_date = serializers.DateTimeField(format="%d-%m-%Y %H:%M")
    client = UserProfileReviewSerializer()
    courier = UserProfileListSerializer()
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
        fields = ["id", "store_name", "store_image", "category",
                  "avr_rating", "count_people", "count_good_grade"]

    def get_avr_rating(self, obj):
        return obj.get_avr_rating()

    def get_count_people(self, obj):
        return obj.get_count_people()

    def get_count_good_grade(self, obj):
        return obj.get_count_good_grade()


# class StoreCreateSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Store
#         fields = '__all__'


class StoreDetailSerializer(serializers.ModelSerializer):
    category = CategorySerializer()
    products = ProductSerializer(many= True, read_only= True)
    contacts = ContactInfoSerializer(many=True, read_only=True)
    store_review = StoreReviewSerializer(many=True, read_only=True)
    store_menu = StoreMenuListSerializer(read_only=True, many=True)
    address = AddressSerializer(many=True, read_only=True)
    avr_rating = serializers.SerializerMethodField()
    count_people = serializers.SerializerMethodField()
    count_good_grade = serializers.SerializerMethodField()
    class Meta:
        model = Store
        fields = ["id", "store_name", "store_image", "category", 'store_menu', "description", "address",
                  "owner", "contacts", "products", "store_review", "avr_rating", "count_people", "count_good_grade"]

    def get_avr_rating(self, obj):
        return obj.get_avr_rating()

    def get_count_people(self, obj):
        return obj.get_count_people()

    def get_count_good_grade(self, obj):
        return obj.get_count_good_grade()


class StoreCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Store
        fields = ["store_name", "store_image", "category", "address", "description", "owner"]


class ProductForItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["product_name", "product_image", "price"]


class CartItemSerializer(serializers.ModelSerializer):
    product = ProductForItemSerializer()
    class Meta:
        model = CartItem
        fields = ['product', 'quantity']


class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)
    class Meta:
        model = Cart
        fields = ['items']


class OrderSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(format="%d-%m-%Y %H:%M")
    class Meta:
        model = Order
        fields = '__all__'


class OrderStatusSerializer(serializers.ModelSerializer):
    cart = CartSerializer()
    client = UserProfileReviewSerializer()
    class Meta:
        model = Order
        fields = ['id', 'cart', 'client', 'status']


class CourierSerializer(serializers.ModelSerializer):
    user = UserProfileListSerializer()
    current_orders = OrderSerializer()
    class Meta:
        model = Courier
        fields = ["user", "current_orders", "status_courier"]

