from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil_view, name="accueil"),
    path('articles/', views.ArticleListView.as_view(), name="liste-articles"),
    path('articles/<article_id>/', views.detail_article_view, name="detail-article"),
]
