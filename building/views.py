from rest_framework.viewsets import ModelViewSet
from .models import ConstructionCompany, Comment, Building
from .serializers import CommentSerializer, BuildingSerializer, ConstructionCompanySerializer, ConstructionCompanyDetailSerializer
from rest_framework.permissions import  IsAuthenticatedOrReadOnly
from django.db.models import Count

class CommentViewSet(ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class BuildingViewSet(ModelViewSet):
    queryset = Building.objects.all().select_related('ConstructionCompany').annotate(comments_count=Count('comments'))
    serializer_class = BuildingSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class ConstructionCompanyViewSet(ModelViewSet):

    permission_classes = [IsAuthenticatedOrReadOnly]
    def get_queryset(self):
        if self.action == 'retrieve':
            return ConstructionCompany.objects.all().prefetch_related(
                'buildings',
                'buildings__ConstructionCompany'
            )
        return ConstructionCompany.objects.all()
    def get_serializer_class(self):
        if self.action == 'retrieve':
            return ConstructionCompanyDetailSerializer
        return ConstructionCompanySerializer

