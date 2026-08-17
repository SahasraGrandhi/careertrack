from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from applications.models import Application
from portfolio.models import Project
from certifications.models import Certification


@login_required
def analytics_dashboard(request):

    applications = Application.objects.filter(
        user=request.user
    )

    projects = Project.objects.filter(
        user=request.user
    )

    certifications = Certification.objects.filter(
        user=request.user
    )

    context = {
        "total_applications": applications.count(),
        "applied_count": applications.filter(status="Applied").count(),
        "interview_count": applications.filter(status="Interview").count(),
        "rejected_count": applications.filter(status="Rejected").count(),
        "offer_count": applications.filter(status="Offer").count(),
        "total_projects": projects.count(),
        "total_certifications": certifications.count(),
    }

    return render(
        request,
        "analytics/dashboard.html",
        context
    )