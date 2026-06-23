from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Article
from django.views.generic import ListView

# Create your views here.


def accueil_view(request):
    context = {
        "x": "Manager RH",
        "y": "M. SEYE",
        "is_connected": False,
        "preferences": ["tech", "sport", "voyage"],
    }
    return render(request, "index.html", context)


# FBV (Function based view)
def liste_articles_view(request):
    articles = Article.objects.filter(publie=True).order_by('-date_creation')
    return render(request, 'liste_articles.html', {'articles': articles})


# CBV (Class based view)
class ArticleListView(ListView):
    model = Article
    template_name = "liste_articles.html"
    context_object_name = "articles"

    def get_queryset(self):
        return Article.objects.filter(publie=True).order_by("-date_creation")


# FBV (Function based view)
def detail_article_view(request, article_id):
    # article = Article.objects.get(id=article_id)
    article = get_object_or_404(Article, id=article_id)
    return render(request, 'details_article.html', {'article': article})