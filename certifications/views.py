from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Certification
from .forms import CertificationForm


@login_required
def certification_list(request):

    certifications = Certification.objects.filter(
        user=request.user
    )

    return render(
        request,
        "certifications/list.html",
        {
            "certifications": certifications
        }
    )


@login_required
def add_certification(request):

    form = CertificationForm(
        request.POST or None
    )

    if form.is_valid():

        certification = form.save(
            commit=False
        )

        certification.user = request.user

        certification.save()

        return redirect(
            "certification_list"
        )

    return render(
        request,
        "certifications/form.html",
        {
            "form": form
        }
    )


@login_required
def certification_detail(request, id):

    certification = get_object_or_404(
        Certification,
        id=id,
        user=request.user
    )

    return render(
        request,
        "certifications/detail.html",
        {
            "certification": certification
        }
    )


@login_required
def update_certification(request, id):

    certification = get_object_or_404(
        Certification,
        id=id,
        user=request.user
    )

    form = CertificationForm(
        request.POST or None,
        instance=certification
    )

    if form.is_valid():

        form.save()

        return redirect(
            "certification_list"
        )

    return render(
        request,
        "certifications/form.html",
        {
            "form": form
        }
    )


@login_required
def delete_certification(request, id):

    certification = get_object_or_404(
        Certification,
        id=id,
        user=request.user
    )

    certification.delete()

    return redirect(
        "certification_list"
    )