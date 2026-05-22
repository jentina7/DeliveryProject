from django.contrib import admin
from .models import *
from modeltranslation.admin import TranslationAdmin, TranslationInlineModelAdmin
from nested_inline.admin import NestedStackedInline, NestedModelAdmin


class ContactInfoInline(admin.TabularInline):
    model = ContactInfo
    extra = 1


class ProductInline(TranslationInlineModelAdmin, NestedStackedInline):
    model = Product
    extra = 1


class StoreMenuInline(TranslationInlineModelAdmin, NestedStackedInline):
    model = StoreMenu
    extra = 1
    inlines = [ProductInline]


class AddressInline(TranslationInlineModelAdmin, admin.TabularInline):
    model = Address
    extra = 1


@admin.register(Category)
class AllAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


@admin.register(Store)
class StoreAdmin(TranslationAdmin, NestedModelAdmin):
    inlines = [ContactInfoInline, AddressInline, StoreMenuInline]

    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


admin.site.register(UserProfile)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(Order)
admin.site.register(Courier)
admin.site.register(StoreReview)
admin.site.register(CourierReview)