from rest_framework import permissions


class CheckCreateStore(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.user.user_role == "владелец":
            return True
        return False


class CheckOwnerStore(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.user == obj.owner


class OwnerReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in ['GET', 'HEAD', 'OPTIONS']:
            return True
        if obj.owner == request.user:
            return True


# class IsStoreOwnerForOrders(permissions.BasePermission):
#     def has_object_permission(self, request, view, obj):
#         if obj.cart.items.exists():
#             store = obj.cart.items.products.store
#             if store.owner == request.user:
#                 return True


class OwnerForReviews(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if obj.product.store.owner == request.user or request.user.user_role == 'клиент':
            return True


class OwnerForOrders(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if obj.client == request.user:
            return True


# class ClientForReviews(permissions.BasePermission):
#     def has_permission(self, request, view):
#         return request.user.user_role == 'клиент'


class CourierForOrders(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.user_role == 'курьер'
    def has_object_permission(self, request, view, obj):
        return obj.status in ["pending", "delivered"]


class UpdateOrderStatus(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.courier == request.user


class CourierForReviews(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.user_role == 'курьер'
    def has_object_permission(self, request, view, obj):
        return obj.courier == request.user


class CheckCourier(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.user_role == 'курьер'