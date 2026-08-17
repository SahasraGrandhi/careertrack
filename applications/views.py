from django.shortcuts import render, redirect, get_object_or_404
from .models import Application
from .forms import ApplicationForm
from django.contrib.auth.decorators import login_required


@login_required
def application_list(request):
    status = request.GET.get('status')

    applications = Application.objects.filter(user=request.user)

    if status:
        applications = applications.filter(status=status)

    return render(request, 'applications/list.html', {'applications': applications})


@login_required
def add_application(request):
    form = ApplicationForm(request.POST or None)

    if form.is_valid():
        obj = form.save(commit=False)
        obj.user = request.user   # 🔥 THIS is the key line
        obj.save()
        return redirect('application_list')

    return render(request, 'applications/form.html', {'form': form})









@login_required
def update_application(request, id):
    app = get_object_or_404(Application, id=id, user=request.user)  # 🔒 secure access

    form = ApplicationForm(request.POST or None, instance=app)

    if form.is_valid():
        form.save()
        return redirect('application_list')

    return render(request, 'applications/form.html', {'form': form})







  


@login_required
def delete_application(request, id):
    app = get_object_or_404(Application, id=id, user=request.user)  # 🔒 secure access
    app.delete()
    return redirect("application_list")




application_list
@login_required
def application_detail(request, id):
    app = get_object_or_404(Application, id=id, user=request.user)  # 🔒 secure access
    return render(request, 'applications/detail.html', {'app': app})