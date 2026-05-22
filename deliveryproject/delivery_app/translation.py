from .models import Store, Category, Product, StoreMenu, Address, ContactInfo, StoreReview
from modeltranslation.translator import TranslationOptions,register

@register(Store)
class StoreTranslationOptions(TranslationOptions):
    fields = ('store_name', 'description')


@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('category_name',)


@register(ContactInfo)
class ContactInfoTranslationOptions(TranslationOptions):
    fields = ('contact_name',)


@register(Address)
class AddressTranslationOptions(TranslationOptions):
    fields = ('address',)


@register(Product)
class ProductTranslationOptions(TranslationOptions):
    fields = ('product_name', 'description')


@register(StoreMenu)
class ProductComboTranslationOptions(TranslationOptions):
    fields = ('menu_name',)


# @register(StoreReview)
# class StoreReviewTranslationOptions(TranslationOptions):
#     fields = ('comment',)