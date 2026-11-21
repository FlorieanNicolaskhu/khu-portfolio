from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand
from django.template.loader import render_to_string

from portfolio.content import HOBBIES, HOBBIES_INTRO, NAV_ITEMS, SKILLS, BIOGRAPHY
from portfolio.forms import ContactForm
from portfolio.views import page_context


class Command(BaseCommand):
    help = "Render a static, non-interactive visual preview for Vercel."

    def handle(self, *args, **options):
        destination = settings.BASE_DIR / "vercel-preview"
        pages = {
            "": ("portfolio/home.html", "home", {}),
            "about": ("portfolio/about.html", "about", {}),
            "skills": (
                "portfolio/skills.html",
                "skills",
                {
                    "development_skills": [s for s in SKILLS if s["group"] == "Development"],
                    "design_skills": [s for s in SKILLS if s["group"] == "Design"],
                },
            ),
            "projects": ("portfolio/projects.html", "projects", {}),
            "contact": (
                "portfolio/contact.html",
                "contact",
                {"form": ContactForm(), "static_preview": True},
            ),
        }
        for folder, (template, active_page, extra) in pages.items():
            path = destination / folder / "index.html" if folder else destination / "index.html"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(
                render_to_string(
                    template,
                    page_context(active_page, **extra),
                ),
                encoding="utf-8",
            )
        self.stdout.write(self.style.SUCCESS(f"Static preview exported to {destination}"))
