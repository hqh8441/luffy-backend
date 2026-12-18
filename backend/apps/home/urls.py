from django.urls import path
from .views import TestView
from rest_framework.routers import DefaultRouter
routers = DefaultRouter()
urlpatterns = [
    path('test/', TestView.as_view(), name='test'),
]
# routers.register(r'test', TestView, basename='test')
# urlpatterns += routers.urls
