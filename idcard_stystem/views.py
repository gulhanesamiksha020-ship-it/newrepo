from django.template.loader import get_template
from django.shortcuts import render

def home(request):
    try:
        template = get_template('home.html')  # Check if template can be found
        return render(request, 'home.html')
    except TemplateDoesNotExist as e:
        print(f"Template loading failed: {e}")
        raise
# idcard_stystem/views.py

def register(request):
    # Your logic here
    return render(request, 'register.html')  # Or another template
