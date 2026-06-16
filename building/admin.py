from django.contrib import admin

from .models import Comment, ConstructionCompany, Building

admin.site.register([Comment, Building, ConstructionCompany])
