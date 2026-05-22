from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField


class UserProfile(AbstractUser):
    phone_number = PhoneNumberField(null=True, blank=True)
    ROLE_CHOICES = (
        ('клиент', 'клиент'),
        ('владелец', 'владелец'),
        ('курьер', 'курьер')
    )
    user_role = models.CharField(max_length=16, choices=ROLE_CHOICES, default='клиент')
    registered_date =  models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f" {self.first_name} - {self.last_name}"


class Category(models.Model):
    category_name = models.CharField(max_length=16, unique=True)

    def __str__(self):
        return self.category_name


class Store(models.Model):
    store_name = models.CharField(max_length=32)
    store_image = models.ImageField(upload_to="store_images/")
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    description = models.TextField()
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    created_date =  models.DateField(auto_now_add=True)

    def __str__(self):
        return self.store_name

    def get_avr_rating(self):
        ratings = self.store_review.all()
        if ratings.exists():
            return round(sum(i.rating for i in ratings) / ratings.count(), 1)
        return 0

    def get_count_people(self):
        total = self.store_review.all()
        if total.exists():
            if total.count() > 3:
                return "+4"
            return total.count()
        return 0

    # def get_count_people(self):
    #     return self.store_review.count()

    def get_count_good_grade(self):
        total = self.store_review.all()
        if total.exists():
            num = 0
            for i in total:
                if i.rating > 3:
                    num +=1
            return f"{round((num * 100)/ total.count())}%"

        return "0%"


class ContactInfo(models.Model):
    contact_name = models.CharField(max_length=30)
    contact_info = PhoneNumberField()
    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name="contacts")

    def __str__(self):
        return f"{self.contact_name} - {self.contact_info}"


class Address(models.Model):
    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name="address")
    address = models.CharField(max_length=50)

    def __str__(self):
        return self.address


class StoreMenu(models.Model):
    menu_name = models.CharField(max_length=32, unique=True)
    menu_image = models.ImageField(upload_to="combo_images/")
    store = models.ForeignKey(Store, related_name="store_menu", on_delete=models.CASCADE)
    # price = models.PositiveIntegerField()
    # description = models.TextField()

    def __str__(self):
        return self.menu_name


class Product(models.Model):
    product_name = models.CharField(max_length=32)
    product_image = models.ImageField(upload_to="product_images/")
    store_menu = models.ForeignKey(StoreMenu, related_name="menu_products", on_delete=models.CASCADE)
    price = models.PositiveIntegerField()
    description = models.TextField()
    quantity = models.PositiveSmallIntegerField(default=1)

    def __str__(self):
        return self.product_name


class Cart(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE, related_name="cart")

    def __str__(self):
        return f"{self.user}"


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, related_name="items", on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveSmallIntegerField(default=1)

    def __str__(self):
        return f"{self.product}, {self.quantity }"


class Order(models.Model):
    client = models.ForeignKey(UserProfile, related_name="orders", on_delete=models.CASCADE)
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    STATUS_CHOICES = (
        ("pending", "pending"),
        ("delivered", "delivered"),
        ("canceled", "canceled")
    )
    status = models.CharField(max_length=32, choices=STATUS_CHOICES, default="pending", null=True, blank=True)
    delivery_address = models.TextField()
    courier = models.ForeignKey(UserProfile, related_name="couriers", on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f" {self.client} - {self.status} - {self.courier}"


class Courier(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name="courier")
    current_orders = models.ForeignKey(Order, related_name="couriers", on_delete=models.CASCADE)
    STATUS_CHOICES = (
        ("available", "available"),
        ("busy", "busy")
    )
    status_courier = models.CharField(max_length=16, choices=STATUS_CHOICES)

    def __str__(self):
        return f" {self.user} - {self.status_courier}"


class StoreReview(models.Model):
    client = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name="store_review")
    comment = models.TextField()
    rating = models.IntegerField(choices=[(i, str(i)) for i in range(1,6)])
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.client} - {self.store}"


class CourierReview(models.Model):
    client = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name="client")
    courier = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name="courier_review")
    rating = models.IntegerField(choices=[(i, str(i)) for i in range(1,6)])
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.client} - {self.rating}"