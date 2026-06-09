from django.urls import include, path
from rest_framework.routers import DefaultRouter

from api.user.views.Cart_View import CartListApiView
from api.user.views.Category_View import CategoryListApiView
from api.user.views.Food_View import FoodListApiView
from api.user.views.Order_View import OrderListApiView



router = DefaultRouter()
router.include_root_view = False

urlpatterns = [

    # path('', include(router.urls)),
    # path('restaurant/', RestaurantViewset.as_view({'get': 'list','post':'create'}), name='restaurant-detail'),
    path('cart/', CartListApiView.as_view()),
    path('category/', CategoryListApiView.as_view()),
    path('food/', FoodListApiView.as_view()),
    path('order/', OrderListApiView.as_view()),
]
