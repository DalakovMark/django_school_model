from django.http import JsonResponse
from main_app.models import Department, Position
from django.db.models import Q

def homework_querysets(request):

    departments_with_managers = Department.objects.filter(
        positions__title__icontains="manager"
    ).order_by("name").distinct()

    active_positions_count = Position.objects.filter(is_active=True).count()

    active_or_hr_positions = Position.objects.filter(
        Q(is_active=True) | Q(department__name="HR")
    ).distinct()

    departments_with_managers_names = Department.objects.filter(
        positions__title__icontains="manager"
    ).values("name").distinct()

    position_names_and_status = Position.objects.order_by("title").values("title", "is_active")

    data = {
        "departments_with_managers": list(departments_with_managers.values("id", "name")),
        "active_positions_count": active_positions_count,
        "active_or_hr_positions": list(active_or_hr_positions.values("id", "title")),
        "departments_with_managers_names": list(departments_with_managers_names),
        "position_names_and_status": list(position_names_and_status),
    }

    return JsonResponse(data)
