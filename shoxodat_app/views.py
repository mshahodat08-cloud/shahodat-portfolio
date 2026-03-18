from django.shortcuts import render, get_object_or_404
from .models import Project, Category

# Bosh sahifa
def home(request):
    projects = Project.objects.filter(is_active=True)
    return render(request, 'home.html', {'projects': projects})

# Bitta project sahifasi
def project_detail(request, id):
    project = get_object_or_404(Project, id=id)
    return render(request, 'detail.html', {'project': project})

# Category bo‘yicha filter
def by_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    projects = Project.objects.filter(category=category)
    return render(request, 'home.html', {
        'projects': projects,
        'category': category
    })