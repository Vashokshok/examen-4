from django.contrib import admin
from rest_framework.routers import DefaultRouter
from .views import PostViewSet, CommentViewSet
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from . import views

route = DefaultRouter()
route.register(r'posts', PostViewSet)
route.register(r'comments', CommentViewSet)

urlpatterns = [
    path('api/', include(route.urls)),
]

urlpatterns += [
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'),name='swagger-ui')
]