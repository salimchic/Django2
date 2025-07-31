# views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q, Avg, Count, Sum, Max, Min
from django.core.paginator import Paginator
from .models import EducationalProgram
from .forms import EducationalProgramForm, FilterForm


def home(request):
    """Главная страница"""
    total_programs = EducationalProgram.objects.count()
    avg_rating = (
        EducationalProgram.objects.aggregate(avg_rating=Avg("rating"))["avg_rating"]
        or 0
    )

    recent_programs = EducationalProgram.objects.all()[:3]

    context = {
        "total_programs": total_programs,
        "avg_rating": round(avg_rating, 2),
        "recent_programs": recent_programs,
    }
    return render(request, "education/home.html", context)


def add_program(request):
    """Добавление новой образовательной программы"""
    if request.method == "POST":
        form = EducationalProgramForm(request.POST)
        if form.is_valid():
            program = form.save()
            messages.success(request, f'Программа "{program.name}" успешно добавлена!')
            # ИСПРАВЛЕНИЕ: перенаправляем на список вместо детальной страницы
            return redirect("program_list")
    else:
        form = EducationalProgramForm()

    return render(request, "education/add_program.html", {"form": form})


def program_list(request):
    """Список всех программ с фильтрацией и сортировкой"""
    form = FilterForm(request.GET)
    programs = EducationalProgram.objects.all()

    if form.is_valid():
        # Поиск
        search = form.cleaned_data.get("search")
        if search:
            programs = programs.filter(
                Q(name__icontains=search)
                | Q(specialty__icontains=search)
                | Q(university__icontains=search)
            )

        # Фильтрация по уровню образования
        degree_level = form.cleaned_data.get("degree_level")
        if degree_level:
            programs = programs.filter(degree_level=degree_level)

        # Фильтрация по форме обучения
        study_type = form.cleaned_data.get("study_type")
        if study_type:
            programs = programs.filter(study_type=study_type)

        # Фильтрация по минимальному рейтингу
        min_rating = form.cleaned_data.get("min_rating")
        if min_rating:
            programs = programs.filter(rating__gte=min_rating)

        # Фильтрация по максимальной стоимости
        max_cost = form.cleaned_data.get("max_cost")
        if max_cost:
            programs = programs.filter(cost_per_year__lte=max_cost)

        # Сортировка
        sort_by = form.cleaned_data.get("sort_by")
        if sort_by:
            programs = programs.order_by(sort_by)

    # Пагинация
    paginator = Paginator(programs, 10)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "form": form,
        "page_obj": page_obj,
        "total_count": programs.count(),
    }
    return render(request, "education/program_list.html", context)


def program_detail(request, pk):
    """Детальная информация о программе"""
    program = get_object_or_404(EducationalProgram, pk=pk)

    # ИСПРАВЛЕНИЕ: добавляем вычисления здесь, а не в шаблоне
    months_total = program.duration_years * 12
    credits_per_year = (
        round(program.credits / program.duration_years)
        if program.duration_years > 0
        else 0
    )
    cost_per_month = round(program.cost_per_year / 12)

    context = {
        "program": program,
        "months_total": months_total,
        "credits_per_year": credits_per_year,
        "cost_per_month": cost_per_month,
    }
    return render(request, "education/program_detail.html", context)


def statistics(request):
    """Статистика по образовательным программам"""
    # Общая статистика
    total_stats = EducationalProgram.objects.aggregate(
        total_programs=Count("id"),
        avg_rating=Avg("rating"),
        avg_cost=Avg("cost_per_year"),
        min_cost=Min("cost_per_year"),
        max_cost=Max("cost_per_year"),
        avg_duration=Avg("duration_years"),
        total_credits=Sum("credits"),
    )

    # Статистика по уровням образования
    degree_stats = (
        EducationalProgram.objects.values("degree_level")
        .annotate(
            count=Count("id"), avg_rating=Avg("rating"), avg_cost=Avg("cost_per_year")
        )
        .order_by("-count")
    )

    # Статистика по формам обучения
    study_type_stats = (
        EducationalProgram.objects.values("study_type")
        .annotate(
            count=Count("id"), avg_rating=Avg("rating"), avg_cost=Avg("cost_per_year")
        )
        .order_by("-count")
    )

    # Статистика по университетам
    university_stats = (
        EducationalProgram.objects.values("university")
        .annotate(
            count=Count("id"), avg_rating=Avg("rating"), avg_cost=Avg("cost_per_year")
        )
        .order_by("-count")[:10]
    )  # Топ 10 университетов

    # Распределение по рейтингу
    rating_distribution = []
    for i in range(1, 6):
        count = EducationalProgram.objects.filter(
            rating__gte=i, rating__lt=i + 1
        ).count()
        if i == 5:  # Для рейтинга 5.0
            count = EducationalProgram.objects.filter(rating=5.0).count()
        rating_distribution.append(
            {"range": f"{i}.0-{i}.9" if i < 5 else "5.0", "count": count}
        )

    context = {
        "total_stats": total_stats,
        "degree_stats": degree_stats,
        "study_type_stats": study_type_stats,
        "university_stats": university_stats,
        "rating_distribution": rating_distribution,
    }
    return render(request, "education/statistics.html", context)
