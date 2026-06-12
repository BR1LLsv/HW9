from django.shortcuts import render, redirect, get_object_or_404
from .models import Vacancy, Article
from .forms import ArticleForm, VacancyForm

def home(request):
    """Главная страница"""
    latest_vacancies = Vacancy.objects.filter(is_active=True).order_by('-created_at')[:3]
    latest_articles = Article.objects.order_by('-created_at')[:3]
    return render(request, "jobs/home.html", {
        "latest_vacancies": latest_vacancies,
        "latest_articles": latest_articles
    })

def vacancies(request):
    """Список всех вакансий"""
    all_vacancies = Vacancy.objects.filter(is_active=True)
    return render(request, "jobs/vacancies.html", {"vacancies": all_vacancies})

def vacancy_detail(request, id):
    """Деталка вакансии"""
    vacancy = get_object_or_404(Vacancy, id=id)
    return render(request, "jobs/vacancy_detail.html", {"vacancy": vacancy})

def articles(request):
    """Список всех статей"""
    all_articles = Article.objects.all().order_by('-created_at')
    return render(request, "jobs/articles.html", {"articles": all_articles})

def article_detail(request, id):
    """Деталка статьи"""
    article = get_object_or_404(Article, id=id)
    return render(request, "jobs/article_detail.html", {"article": article})

def add_article(request):
    """Добавление статьи через форму"""
    if request.method == "POST":
        form = ArticleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("articles")
    else:
        form = ArticleForm()
    return render(request, "jobs/add_article.html", {"form": form})

def add_vacancy(request):
    """Добавление новой вакансии через форму"""
    if request.method == "POST":
        form = VacancyForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("vacancies")
    else:
        form = VacancyForm()
    return render(request, "jobs/add_vacancy.html", {"form": form})

def about(request):
    """Страница о нас"""
    return render(request, "jobs/about.html")