from django.urls import path, include
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('',views.cart_summary,name="cart_summary"),
    path('add/',views.cart_add,name="cart_add"),
    path('delete/',views.cart_delete,name="cart_delete"),
    path('update/',views.cart_update,name="cart_update"),
    path('checkout/', views.checkout, name='checkout'),
    path('order_confirm/<int:order_id>/', views.order_confirm, name='order_confirm'),
]
