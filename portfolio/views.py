from django.contrib import messages
from django.shortcuts import redirect, render

from .content import BIOGRAPHY, HOBBIES, HOBBIES_INTRO, NAV_ITEMS, SKILLS
from .forms import ContactForm


def page_context(active_page, **extra):
    return {
        "active_page": active_page,
        "nav_items": NAV_ITEMS,
        "biography": BIOGRAPHY,
        "hobbies_intro": HOBBIES_INTRO,
        "hobbies": HOBBIES,
        "skills": SKILLS,
        **extra,
    }


def home(request):
    return render(request, "portfolio/home.html", page_context("home"))


def about(request):
    return render(request, "portfolio/about.html", page_context("about"))


def skills(request):
    development = [item for item in SKILLS if item["group"] == "Development"]
    design = [item for item in SKILLS if item["group"] == "Design"]
    return render(
        request,
        "portfolio/skills.html",
        page_context("skills", development_skills=development, design_skills=design),
    )


def projects(request):
    return render(request, "portfolio/projects.html", page_context("projects"))


def contact(request):
    form = ContactForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(
            request,
            "Thanks for reaching out. Your message has been saved on this local app.",
        )
        return redirect("contact")
    return render(
        request, "portfolio/contact.html", page_context("contact", form=form)
    )
