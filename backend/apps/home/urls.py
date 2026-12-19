from django.urls import path
from .views import (
    NavHeaderListAPIView,
    NavFooterListAPIView,
    BannerListAPIView
)

urlpatterns = [
    path('nav/headers', NavHeaderListAPIView.as_view(), name='nav-headers'),
    path('nav/footers', NavFooterListAPIView.as_view(), name='nav-footers'),
    path('banners', BannerListAPIView.as_view(), name='banners'),
]
