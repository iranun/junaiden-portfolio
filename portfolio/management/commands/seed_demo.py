"""Add sample profile and projects para makita agad ang itsura ng portfolio.

Pwede mong i-edit o burahin lahat ng ito sa Admin later.
"""
from django.core.management.base import BaseCommand

from portfolio.models import Profile, Project

SAMPLE_PROJECTS = [
    {
        "title": "Student Information System",
        "slug": "student-information-system",
        "summary": "Web-based records system para sa enrollment, grades, at student profiles.",
        "details": (
            "Isang capstone-style na sistema para mas madaling pamahalaan ang records ng mga "
            "mag-aaral. May role-based access para sa admin at gumagamit ng relational database "
            "para sa malinis at maaasahang data."
        ),
        "year": 2026,
        "category": Project.Category.SYSTEM,
        "role": "Full-stack Developer",
        "tech": "Django, PostgreSQL, HTML, CSS, JavaScript",
        "featured": True,
    },
    {
        "title": "Personal Portfolio Website",
        "slug": "personal-portfolio-website",
        "summary": "Responsive portfolio na nagpapakita ng mga proyekto, education, at contact info.",
        "details": (
            "Simple at malinis na portfolio na gumagana sa desktop, laptop, at Android phone. "
            "May admin panel para mag-update ng trabaho nang hindi nag-e-edit ng code."
        ),
        "year": 2026,
        "category": Project.Category.WEB,
        "role": "Developer",
        "tech": "Django, PostgreSQL, Bootstrap-free CSS",
        "featured": True,
    },
    {
        "title": "Inventory Tracker",
        "slug": "inventory-tracker",
        "summary": "Dashboard para sa pagsubaybay ng stock, item movements, at low-stock alerts.",
        "details": (
            "Ginawa para sa maliit na negosyo: madaling mag-add ng item, mag-adjust ng quantity, "
            "at makita ang buwanang ulat ng labas-pasok ng produkto."
        ),
        "year": 2025,
        "category": Project.Category.WEB,
        "role": "Backend & Front-end",
        "tech": "Python, Django, SQLite, Chart.js",
        "featured": True,
    },
    {
        "title": "Campus Event Finder",
        "slug": "campus-event-finder",
        "summary": "Mobile-friendly na listahan ng mga university events at announcements.",
        "details": (
            "Nagtulong para mas madaling makita ng mga estudyante ang mga upcoming activities "
            "sa campus gamit ang filters ayon sa petsa at kategorya."
        ),
        "year": 2024,
        "category": Project.Category.MOBILE,
        "role": "App Developer",
        "tech": "HTML, CSS, JavaScript, Firebase",
    },
    {
        "title": "Task & Study Planner",
        "slug": "task-and-study-planner",
        "summary": "Simple to-do at study schedule app na may progress tracking.",
        "details": (
            "Personal productivity tool na ginawa habang nag-aaral ng BSCS. "
            "May priority tags at weekly view para manatiling organisado."
        ),
        "year": 2023,
        "category": Project.Category.WEB,
        "role": "Solo Developer",
        "tech": "Python, Flask, JavaScript",
    },
    {
        "title": "Landing Page for Local Shop",
        "slug": "landing-page-for-local-shop",
        "summary": "Magaan at mabilis na landing page para sa isang lokal na negosyo.",
        "details": (
            "Unang freelance-style na trabaho: malinaw na layout, product showcase, "
            "at contact button na gumagana sa anumang laki ng screen."
        ),
        "year": 2022,
        "category": Project.Category.DESIGN,
        "role": "Web Designer & Developer",
        "tech": "HTML, CSS, JavaScript",
    },
]


class Command(BaseCommand):
    help = "Magdagdag ng sample profile at projects (pwedeng i-edit/burahin sa Admin)."

    def handle(self, *args, **options):
        Profile.objects.get_or_create(pk=1)
        created = 0
        for data in SAMPLE_PROJECTS:
            _, was_created = Project.objects.get_or_create(slug=data["slug"], defaults=data)
            created += int(was_created)
        self.stdout.write(
            self.style.SUCCESS(
                f"Tapos! {created} sample projects ang nadagdag. "
                "I-edit o burahin ang mga ito sa /admin/ kapag handa ka na."
            )
        )
