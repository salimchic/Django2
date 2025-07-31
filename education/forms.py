# forms.py
from django import forms
from .models import EducationalProgram


class EducationalProgramForm(forms.ModelForm):
    class Meta:
        model = EducationalProgram
        fields = [
            "name",
            "specialty",
            "university",
            "degree_level",
            "duration_years",
            "cost_per_year",
            "study_type",
            "rating",
            "credits",
        ]
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Введите название программы",
                }
            ),
            "specialty": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Введите специальность"}
            ),
            "university": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Введите название университета",
                }
            ),
            "degree_level": forms.Select(attrs={"class": "form-select"}),
            "duration_years": forms.NumberInput(
                attrs={"class": "form-control", "min": 1, "max": 8}
            ),
            "cost_per_year": forms.NumberInput(
                attrs={"class": "form-control", "step": 0.01, "placeholder": "0.00"}
            ),
            "study_type": forms.Select(attrs={"class": "form-select"}),
            "rating": forms.NumberInput(
                attrs={"class": "form-control", "step": 0.1, "min": 1.0, "max": 5.0}
            ),
            "credits": forms.NumberInput(
                attrs={"class": "form-control", "min": 60, "max": 300}
            ),
        }


class FilterForm(forms.Form):
    search = forms.CharField(
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Поиск по названию, специальности или университету...",
            }
        ),
    )
    degree_level = forms.ChoiceField(
        choices=[("", "Все уровни")] + EducationalProgram.DEGREE_LEVELS,
        required=False,
        widget=forms.Select(attrs={"class": "form-select"}),
    )
    study_type = forms.ChoiceField(
        choices=[("", "Все формы")] + EducationalProgram.STUDY_TYPES,
        required=False,
        widget=forms.Select(attrs={"class": "form-select"}),
    )
    min_rating = forms.FloatField(
        required=False,
        min_value=1.0,
        max_value=5.0,
        widget=forms.NumberInput(
            attrs={"class": "form-control", "step": 0.1, "placeholder": "Мин. рейтинг"}
        ),
    )
    max_cost = forms.DecimalField(
        required=False,
        max_digits=10,
        decimal_places=2,
        widget=forms.NumberInput(
            attrs={
                "class": "form-control",
                "step": 1000,
                "placeholder": "Макс. стоимость в год",
            }
        ),
    )

    sort_by = forms.ChoiceField(
        choices=[
            ("name", "По названию"),
            ("-name", "По названию (убыв.)"),
            ("rating", "По рейтингу"),
            ("-rating", "По рейтингу (убыв.)"),
            ("cost_per_year", "По стоимости"),
            ("-cost_per_year", "По стоимости (убыв.)"),
            ("duration_years", "По длительности"),
            ("-duration_years", "По длительности (убыв.)"),
            ("-created_at", "По дате добавления"),
        ],
        required=False,
        initial="-created_at",
        widget=forms.Select(attrs={"class": "form-select"}),
    )
