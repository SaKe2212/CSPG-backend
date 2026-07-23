from django.urls import path
from .views import (
    api_top_products, cart_view, cart_api_list, add_to_cart_api, remove_from_cart_api,
    delete_cart_item_api, recommendations_api, product_list_view, product_detail_view, add_product_view,
    api_product_list, api_product_detail, api_add_product,user_rating_api , api_update_product, api_delete_product
)
from .views import (
    purchase_history, PurchaseHistoryAPI, CreateOrderAPI, OrderHistoryAPI, HomeView
)
urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('cart/', cart_view, name='cart'),
    path('api/', cart_api_list, name='cart_api_list'),
    path('api/add/<int:product_id>/', add_to_cart_api, name='add_to_cart_api'),
    path('api/remove/<int:product_id>/', remove_from_cart_api, name='remove_from_cart_api'),
    path('api/delete/<int:product_id>/', delete_cart_item_api, name='delete_cart_item_api'),
    path('api/recommendations/', recommendations_api, name='recommendations_api'),


    path('products/', product_list_view, name='product_list'),
    path('products/add/', add_product_view, name='add_product'),
    path('products/<int:product_id>/', product_detail_view, name='product_detail'),

    path('api/', api_product_list, name='api_product_list'),
    path('api/<int:product_id>/', api_product_detail, name='api_product_detail'),
    path('api/add/', api_add_product, name='api_add_product'),
    path('api/update/<int:product_id>/', api_update_product, name='api_update_product'),
    path('api/delete/<int:product_id>/', api_delete_product, name='api_delete_product'),
    path('api/top/', api_top_products, name='api_top_products'),
    path('api/user/<int:user_id>/rating/', user_rating_api, name='user_rating_api'),
    path('history/', purchase_history, name='history'),
    path('api/history/', PurchaseHistoryAPI.as_view(), name='api_history'),
    path('api/create-order/', CreateOrderAPI.as_view()),
    path('api/history/', OrderHistoryAPI.as_view()),
]
