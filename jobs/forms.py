from django import forms
from .models import Article, Vacancy

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ["title", "short_description", "content"]

class VacancyForm(forms.ModelForm):
    class Meta:
        model = Vacancy
        fields = ["title", "company", "location", "experience", "salary", "description", "is_active"]