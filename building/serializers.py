from rest_framework import serializers
from .models import ConstructionCompany, Comment, Building

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model= Comment
        fields = '__all__'

class BuildingSerializer(serializers.ModelSerializer):
    ConstructionCompanyName = serializers.CharField(source='ConstructionCompany.name', read_only=True)
    comments_count = serializers.SerializerMethodField()
    class Meta:
        model = Building
        fields = ['name', 'ConstructionCompanyName', 'comments_count']

    def get_comments_count(self, obj):
        return getattr(obj, 'comments_count', obj.comments.count())

class ConstructionCompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = ConstructionCompany
        fields = '__all__'
        depth = 1
class ConstructionCompanyDetailSerializer(serializers.ModelSerializer):

    buildings = BuildingSerializer(many=True, read_only=True)

    class Meta:
        model = ConstructionCompany
        fields = '__all__'
