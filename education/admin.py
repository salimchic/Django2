# admin.py
from django.contrib import admin
from .models import EducationalProgram


@admin.register(EducationalProgram)
class EducationalProgramAdmin(admin.ModelAdmin):
    list_display = [
        "name",
        "university",
        "specialty",
        "degree_level",
        "study_type",
        "duration_years",
        "cost_per_year",
        "rating",
        "created_at",
    ]
    list_filter = ["degree_level", "study_type", "rating", "created_at"]
    search_fields = ["name", "university", "specialty"]
    ordering = ["-created_at"]

    fieldsets = (
        ("Основная информация", {"fields": ("name", "specialty", "university")}),
        (
            "Характеристики программы",
            {"fields": ("degree_level", "study_type", "duration_years", "credits")},
        ),
        ("Финансовая информация", {"fields": ("cost_per_year",)}),
        ("Оценка", {"fields": ("rating",)}),
    )

    readonly_fields = ["created_at", "updated_at"]

    def get_readonly_fields(self, request, obj=None):
        if obj:  # Редактирование существующего объекта
            return self.readonly_fields + ["created_at", "updated_at"]
        return self.readonly_fields
