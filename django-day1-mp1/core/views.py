from django.shortcuts import render
from .models import Project, Skill
# Create your views here.
def home(request):
    featured = Project.objects.filter(featured=True)
    return render(request, 'home.html', {'featured': featured})

def about(request):
    skills = Skill.objects.all().order_by('-is_primary', '-level', 'name')
    return render(request, 'about.html', {'skills': skills})

def projects(request):
    items = Project.objects.all().order_by('-id')
    return render(request, 'projects.html', {'projects': items})

def contact(request):
    return render(request, 'contact.html')