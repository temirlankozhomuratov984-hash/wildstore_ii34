from rest_framework import routers
from django.urls import path, include
from .views import (UserProfileViewSet, CategoryListAPIView, SubCategoryListAPIView,
                    ProductListAPIView, ReviewViewSet, LoginView, LogoutView, RegisterView,
                    CategoryDetailAPIView, SubCategoryDetailAPIView, ProductDetailAPIView, CartViewSet, CartItemViewSet)
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework import permissions
from django.conf import settings

schema_view = get_schema_view(
    openapi.Info(
        title="Episyche Technologies",
        default_version='v1',),
    public=True,
    permission_classes=(permissions.AllowAny,),
)


router = routers.DefaultRouter()

router.register(r'user', UserProfileViewSet)
router.register(r'review', ReviewViewSet)
#router.register(r'cart', CartViewSet)
#router.register(r'cart_item', CartItemViewSet)

urlpatterns =  [
    path('', include(router.urls)),

    path( 'register/', RegisterView.as_view(), name='user_register'),
    path( 'login/', LoginView.as_view(), name='user_login'),
    path( 'logout/', LogoutView.as_view(), name='user_logout'),

    path('category/', CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/',CategoryDetailAPIView.as_view(), name='category_detail'),
    path('subcategory/', SubCategoryListAPIView.as_view(), name='subcategory_list'),
    path('subcategory/<int:pk>/', SubCategoryDetailAPIView.as_view(), name='subcategory_detail' ),
    path('product/', ProductListAPIView.as_view(), name='product_list'),
    path('product/<int:pk>/',ProductDetailAPIView.as_view(), name='product_detail'),
    path('docs/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('accounts/', include('allauth.urls')),
    path('cart/', CartViewSet.as_view(), name = 'cart_detail'),
    path('cart_items/',CartItemViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('cart_items/<int:pk>/',CartItemViewSet.as_view({'put':'update','delete': 'destroy'})),
]
