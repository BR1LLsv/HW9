from django.db import models

class Vacancy(models.Model):
    """Модель вакансии"""
    title = models.CharField(max_length=200, verbose_name="Назва вакансії")
    company = models.CharField(max_length=100, verbose_name="Компанія")
    location = models.CharField(max_length=100, verbose_name="Місто")
    experience = models.CharField(max_length=50, verbose_name="Досвід роботи")
    salary = models.IntegerField(verbose_name="Зарплата")
    description = models.TextField(verbose_name="Опис вакансії")
    is_active = models.BooleanField(default=True, verbose_name="Активна")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата створення")

    def __str__(self):
        return f"{self.title} - {self.company}"


class Article(models.Model):
    """Модель статьи"""
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    short_description = models.TextField(verbose_name="Короткий опис")
    content = models.TextField(verbose_name="Текст статті")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title