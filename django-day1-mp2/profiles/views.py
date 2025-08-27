from django.shortcuts import render

# Create your views here.

def home(request):
    context = {
        'name': 'Jeno Ranjan J',
        'role': 'Python Full-stack Developer',
        'company': 'Vetri It Systems',
        'bio': 'Building clean interfaces and fast web apps.',
        'email': 'jeno@gmail.com',
        'phone': '+91 90000 00000',
        'website': 'https://jeno.dev',
        'location': 'Chennai, India',
        'linkedin': 'https://www.linkedin.com/in/jeno',
        'github': 'https://github.com/jeno',
        'twitter': 'https://twitter.com/jeno',
        'image_path': 'img/profile.jpg',
    }
    return render(request, 'profiles/home.html', context)