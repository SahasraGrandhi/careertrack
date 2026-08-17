from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from applications.models import Application
from certifications.models import Certification
from portfolio.models import Project



def landing(request):
    return render(request, "core/landing.html")


@login_required
def dashboard(request):

    applications = Application.objects.filter(user=request.user)
    projects = Project.objects.filter(user=request.user)
    certifications = Certification.objects.filter(user=request.user)

    context = {

        "application_count": applications.count(),

        "project_count": projects.count(),

        "certification_count": certifications.count(),

        "recent_applications": applications.order_by("-applied_date")[:5],

        "recent_projects": projects.order_by("-project_date")[:5],
    }

    return render(request, "core/dashboard.html", context)

def tour(request):
    demo_applications = [
        {
            "company": "Google",
            "role": "Software Engineer Intern",
            "status": "Interview",
        },
        {
            "company": "Microsoft",
            "role": "Product Analyst Intern",
            "status": "Applied",
        },
        {
            "company": "Amazon",
            "role": "Cloud Engineer Intern",
            "status": "Offer",
        },
    ]

    demo_projects = [
        {
            "title": "CareerTrack",
            "status": "Completed",
        },
        {
            "title": "Weather Application",
            "status": "Completed",
        },
        {
            "title": "Expense Tracker",
            "status": "In Progress",
        },
    ]

    context = {
        "application_count": 12,
        "project_count": 6,
        "certification_count": 9,
        "recent_applications": demo_applications,
        "recent_projects": demo_projects,
    }

    return render(request, "core/tour.html", context)