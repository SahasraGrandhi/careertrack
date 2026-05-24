from django.shortcuts import render, redirect, get_object_or_404
from .models import Project
from .forms import ProjectForm
from django.contrib.auth.decorators import login_required


@login_required
def project_list(request):
    query = request.GET.get('q')
    status = request.GET.get('status')

    projects = Project.objects.all()

    if query:
        projects = projects.filter(title__icontains=query)

    if status:
        projects = projects.filter(status=status)

    return render(request, 'portfolio/list.html', {'projects': projects})


@login_required
def add_project(request):
    form = ProjectForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('project_list')
    return render(request, 'portfolio/form.html', {'form': form})


@login_required
def update_project(request, id):
    project = get_object_or_404(Project, id=id)
    form = ProjectForm(request.POST or None, instance=project)

    if form.is_valid():
        form.save()
        return redirect('project_list')

    return render(request, 'portfolio/form.html', {'form': form})


@login_required
def delete_project(request, id):
    project = get_object_or_404(Project, id=id)
    project.delete()
    return redirect('project_list')


@login_required
def project_detail(request, id):
    project = get_object_or_404(Project, id=id)
    return render(request, 'portfolio/detail.html', {'project': project})