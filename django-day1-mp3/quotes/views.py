from django.shortcuts import render

# Create your views here.
import random

QUOTES = [
    {"text": "The future depends on what you do today.", "author": "Mahatma Gandhi"},
    {"text": "Believe you can and you're halfway there.", "author": "Theodore Roosevelt"},
    {"text": "Do what you can, with what you have, where you are.", "author": "Theodore Roosevelt"},
    {"text": "It always seems impossible until it’s done.", "author": "Nelson Mandela"},
    {"text": "Success is not final, failure is not fatal: it is the courage to continue that counts.", "author": "Winston Churchill"},
    {"text": "Dream big and dare to fail.", "author": "Norman Vaughan"},
    {"text": "Well begun is half done.", "author": "Aristotle"},
    {"text": "Act as if what you do makes a difference. It does.", "author": "William James"},
    {"text": "Everything you can imagine is real.", "author": "Pablo Picasso"},
    {"text": "Turn your wounds into wisdom.", "author": "Oprah Winfrey"}
]

def home(request):
    quote = random.choice(QUOTES)
    return render(request, 'quotes/home.html', {'quote': quote})

def about(request):
    return render(request, 'quotes/about.html')

def contact(request):
    return render(request, 'quotes/contact.html')