from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render

from .models import Profile, Project


def healthz(request):
    """Simple health check endpoint para sa Render."""
    return HttpResponse("ok-v2-static-fallback", content_type="text/plain")


def home(request):
    profile = Profile.objects.first()
    projects = Project.objects.all()

    # Simple filters gamit ang URL (?year=2025&category=Web+App&q=...)
    year = request.GET.get("year", "").strip()
    category = request.GET.get("category", "").strip()
    query = request.GET.get("q", "").strip()

    if year.isdigit():
        projects = projects.filter(year=int(year))
    if category:
        projects = projects.filter(category=category)
    if query:
        projects = projects.filter(
            Q(title__icontains=query)
            | Q(summary__icontains=query)
            | Q(tech__icontains=query)
            | Q(role__icontains=query)
        )

    years = Project.objects.values_list("year", flat=True).distinct().order_by("-year")
    categories = Project.Category.values

    # Unique tech chips mula sa lahat ng projects (para sa About section)
    skills = []
    for item in Project.objects.exclude(tech="").values_list("tech", flat=True):
        for tag in (t.strip() for t in item.split(",")):
            if tag and tag not in skills:
                skills.append(tag)
        if len(skills) >= 12:
            break

    context = {
        "profile": profile,
        "projects": projects,
        "years": years,
        "categories": categories,
        "skills": skills,
        "total_projects": Project.objects.count(),
        "total_years": len(years),
        "filters": {"year": year, "category": category, "q": query},
    }
    return render(request, "portfolio/home.html", context)


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    return render(
        request,
        "portfolio/project_detail.html",
        {
            "project": project,
            "profile": Profile.objects.first(),
        },
    )
