from django.shortcuts import render
from .models import Food

def home(request):
    data = Food.objects.all()
    return render(request, 'orm.html', {'data': data})