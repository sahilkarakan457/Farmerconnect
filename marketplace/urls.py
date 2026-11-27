
from django.urls import path
from . import views

urlpatterns = [

    # Marketplace homepage
    path(
        '',
        views.product_list,
        name='product_list'
    ),

    # Add product
    path(
        'add/',
        views.add_product,
        name='add_product'
    ),

    # Edit product
    path(
        'edit/<int:product_id>/',
        views.edit_product,
        name='edit_product'
    ),

    # Delete product
    path(
        'delete/<int:product_id>/',
        views.delete_product,
        name='delete_product'
    ),

    # My products
    path(
        'my-products/',
        views.my_products,
        name='my_products'
    ),

    # NEW: Product details page
    path(
        'product/<int:product_id>/',
        views.product_detail,
        name='product_detail'
    ),

]
