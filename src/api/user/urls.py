from django.urls import path

from api.user.views.Cart_View import CartListApiView, CartCreateApiView, CartUpdateApiView, CartDestroyApiView
from api.user.views.Order_View import OrderListApiView, OrderCreateApiView, OrderUpdateApiView, OrderDestroyApiView
from api.user.views.Category_View import CategoryListApiView, CategoryCreateApiView, CategoryUpdateApiView, CategoryDestroyApiView
from api.user.views.Food_View import FoodListApiView, FoodCreateApiView, FoodUpdateApiView, FoodDestroyApiView



urlpatterns = [

    # Category
    path('category/', CategoryListApiView.as_view()),
    path('category/create/', CategoryCreateApiView.as_view()),
    path('category/update/<int:pk>', CategoryUpdateApiView.as_view()),
    path('category/delete/<int:pk>', CategoryDestroyApiView.as_view()),

    # Food
    path('food/', FoodListApiView.as_view()),
    path('food/create/', FoodCreateApiView.as_view()),
    path('food/update/<int:pk>', FoodUpdateApiView.as_view()),
    path('food/delete/<int:pk>', FoodDestroyApiView.as_view()),

    # Cart
    path('cart/', CartListApiView.as_view()),
    path('cart/create/', CartCreateApiView.as_view()),
    path('cart/update/<int:pk>', CartUpdateApiView.as_view()),
    path('cart/delete/<int:pk>', CartDestroyApiView.as_view()),

    # Order
    path('order/', OrderListApiView.as_view()),
    path('order/create/', OrderCreateApiView.as_view()),
    path('order/update/<int:pk>', OrderUpdateApiView.as_view()),
    path('order/delete/<int:pk>', OrderDestroyApiView.as_view()),
]