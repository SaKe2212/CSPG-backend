from django.urls import path
from .views import (
    api_top_products, cart_view, cart_api_list, add_to_cart_api, remove_from_cart_api,
    delete_cart_item_api, recommendations_api, product_list_view, product_detail_view, add_product_view,
    api_product_list, api_product_detail, api_add_product, api_update_product, api_delete_product
)

urlpatterns = [
    path('', cart_view, name='cart'),
    path('api/', cart_api_list, name='cart_api_list'),
    path('api/add/<int:product_id>/', add_to_cart_api, name='add_to_cart_api'),
    path('api/remove/<int:product_id>/', remove_from_cart_api, name='remove_from_cart_api'),
    path('api/delete/<int:product_id>/', delete_cart_item_api, name='delete_cart_item_api'),
    path('api/recommendations/', recommendations_api, name='recommendations_api'),


    path('', product_list_view, name='product_list'),
    path('<int:product_id>/', product_detail_view, name='product_detail'),
    path('add/', add_product_view, name='add_product'),

    path('api/', api_product_list, name='api_product_list'),
    path('api/<int:product_id>/', api_product_detail, name='api_product_detail'),
    path('api/add/', api_add_product, name='api_add_product'),
    path('api/update/<int:product_id>/', api_update_product, name='api_update_product'),
    path('api/delete/<int:product_id>/', api_delete_product, name='api_delete_product'),
    path('api/top/', api_top_products, name='api_top_products'),
]