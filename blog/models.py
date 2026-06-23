from django.db import models


# Create your models here.
class Categorie(models.Model):
   nom = models.CharField(max_length=100)
   
   def __str__(self):
     return self.nom

class Article(models.Model):
   categorie = models.ForeignKey(Categorie, on_delete=models.SET_NULL, null=True, related_name="articles")
   titre = models.CharField(max_length=200)
   contenu = models.TextField()
   date_creation = models.DateTimeField(auto_now_add=True)
   publie = models.BooleanField(default=False)
   
   def __str__(self):
     return self.titre
   
   def __repr__(self):
     return f"<Articles {self.id}>"


class Tag(models.Model):
   nom = models.CharField(max_length=100)
   articles = models.ManyToManyField(Article, related_name="tags")
