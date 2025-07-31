# models.py
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class EducationalProgram(models.Model):
    STUDY_TYPES = [
        ('full_time', 'Очное'),
        ('part_time', 'Заочное'),
        ('distance', 'Дистанционное'),
        ('evening', 'Вечернее'),
    ]
    
    DEGREE_LEVELS = [
        ('bachelor', 'Бакалавриат'),
        ('master', 'Магистратура'),
        ('specialist', 'Специалитет'),
        ('phd', 'Аспирантура'),
    ]
    
    name = models.CharField(
        max_length=200, 
        verbose_name="Название программы",
        help_text="Полное название образовательной программы"
    )
    specialty = models.CharField(
        max_length=150, 
        verbose_name="Специальность",
        help_text="Направление подготовки или специальность"
    )
    university = models.CharField(
        max_length=200,
        verbose_name="Университет",
        help_text="Название учебного заведения"
    )
    degree_level = models.CharField(
        max_length=20,
        choices=DEGREE_LEVELS,
        verbose_name="Уровень образования"
    )
    duration_years = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(8)],
        verbose_name="Длительность (лет)",
        help_text="Продолжительность обучения в годах"
    )
    cost_per_year = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        verbose_name="Стоимость в год (руб.)",
        help_text="Стоимость обучения за один учебный год"
    )
    study_type = models.CharField(
        max_length=20,
        choices=STUDY_TYPES,
        verbose_name="Форма обучения"
    )
    rating = models.FloatField(
        validators=[MinValueValidator(1.0), MaxValueValidator(5.0)],
        verbose_name="Рейтинг",
        help_text="Рейтинг программы от 1 до 5"
    )
    credits = models.IntegerField(
        validators=[MinValueValidator(60), MaxValueValidator(300)],
        verbose_name="Количество кредитов",
        help_text="Общее количество зачетных единиц"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата добавления"
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Дата обновления"
    )
    
    class Meta:
        verbose_name = "Образовательная программа"
        verbose_name_plural = "Образовательные программы"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} ({self.university})"
    
    @property
    def total_cost(self):
        """Общая стоимость обучения"""
        return self.cost_per_year * self.duration_years
    
    @property
    def cost_per_credit(self):
        """Стоимость за один кредит"""
        return self.total_cost / self.credits if self.credits > 0 else 0