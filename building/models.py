from django.db import models
from django.contrib.auth.models import User

class ConstructionCompany(models.Model):
    name = models.CharField(max_length=200, unique=True)
    number = models.CharField(max_length=15)

    def __str__(self):
        return self.name

class Building(models.Model):
    name = models.CharField(max_length=150)
    ConstructionCompany = models.ForeignKey(ConstructionCompany, on_delete=models.SET_NULL,null=True, related_name='buildings')

    def __str__(self):
        return self.name

class Comment(models.Model):
    text = models.TextField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    building = models.ForeignKey(Building, on_delete=models.CASCADE, related_name='comments')

    def __str__(self):
        return self.text