from django.contrib import admin
from .models import Article, Categorie, Tag
# Register your models here.

# Enregistrement des modèles sur le site d'admin de Django
admin.site.register(Article)
admin.site.register(Categorie)
admin.site.register(Tag)
