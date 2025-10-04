from django.shortcuts import render

def index(request):
    """Landing page view"""
    return render(request, 'index.html')

def analysis(request):
    """Analysis tool page view"""
    return render(request, 'analysis.html')

def contact(request):
    """Contact page view"""
    return render(request, 'contact.html')