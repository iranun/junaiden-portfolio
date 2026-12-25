from django.db import models


class Profile(models.Model):
    """Iisang record lang para sa personal info (editable sa Admin)."""

    full_name = models.CharField(max_length=100, default="Junaiden Alon")
    role = models.CharField(max_length=120, default="Developer")
    headline = models.CharField(
        max_length=200,
        default="Building clean, useful web apps — one project at a time.",
    )
    about = models.TextField(
        blank=True,
        default=(
            "BS Computer Science graduate from the University of Southern Mindanao "
            "(USM) Kabacan. I enjoy turning ideas into simple, reliable software "
            "and learning something new with every build."
        ),
    )
    school = models.CharField(
        max_length=160,
        default="University of Southern Mindanao (USM) — Kabacan",
    )
    degree = models.CharField(max_length=120, default="BS in Computer Science")
    location = models.CharField(max_length=120, default="Kabacan, Cotabato, Philippines")
    email = models.EmailField(blank=True, default="")
    github_url = models.URLField(blank=True, default="")
    linkedin_url = models.URLField(blank=True, default="")
    availability = models.CharField(max_length=80, default="Open to opportunities")

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profile (1 record)"

    def __str__(self):
        return self.full_name


class Project(models.Model):
    """Isang row = isang natapos na trabaho / project."""

    class Category(models.TextChoices):
        WEB = "Web App", "Web App"
        MOBILE = "Mobile App", "Mobile App"
        SYSTEM = "Information System", "Information System"
        DESIGN = "UI / Design", "UI / Design"
        OTHER = "Other", "Other"

    title = models.CharField(max_length=150)
    slug = models.SlugField(max_length=170, unique=True)
    summary = models.CharField(
        max_length=260,
        help_text="Maikling description na lalabas sa project card.",
    )
    details = models.TextField(
        blank=True,
        help_text="Buong kwento ng project: problema, solusyon, at natutunan (optional).",
    )
    year = models.PositiveSmallIntegerField(
        default=2026,
        help_text="Taon ng pagtapos ng trabaho.",
    )
    category = models.CharField(
        max_length=30, choices=Category.choices, default=Category.WEB
    )
    role = models.CharField(max_length=100, blank=True, help_text="Hal. Developer, Front-end")
    tech = models.CharField(
        max_length=250,
        blank=True,
        help_text="Hiwalayin ng comma, hal. Django, PostgreSQL, JavaScript",
    )
    live_url = models.URLField(blank=True, verbose_name="Live demo URL")
    repo_url = models.URLField(blank=True, verbose_name="GitHub / Source URL")
    image_url = models.URLField(
        blank=True,
        verbose_name="Screenshot URL (optional)",
        help_text="Kung walang image, awtomatikong magkakaroon ng color cover.",
    )
    featured = models.BooleanField(
        default=False,
        help_text="I-check para i-highlight sa pinaka-unang section.",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-year", "-created_at"]
        verbose_name = "Project / Work"
        verbose_name_plural = "Projects / Works"

    def __str__(self):
        return f"{self.title} ({self.year})"

    @property
    def tech_list(self):
        return [item.strip() for item in self.tech.split(",") if item.strip()]
