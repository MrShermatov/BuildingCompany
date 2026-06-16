from django.urls import path, include
from .views import CommentViewSet, BuildingViewSet, ConstructionCompanyViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()

router.register('comments', CommentViewSet, basename='comment')
router.register('buildings', BuildingViewSet, basename='building')
router.register('construction-companies', ConstructionCompanyViewSet, basename='constructioncompany')

urlpatterns = [
    path('', include(router.urls)),
]