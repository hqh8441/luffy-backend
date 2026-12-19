from django.urls import path
from .views import (
    NavHeaderListAPIView,
    NavFooterListAPIView
)

urlpatterns = [
    path('nav/headers', NavHeaderListAPIView.as_view(), name='nav-headers'),
    path('nav/footers', NavFooterListAPIView.as_view(), name='nav-footers'),
]
