from .models import Briyani
from django.shortcuts import render

# Create your views here.
def briyani_page(request):
    briyani_list = Briyani.objects.all()
    return render(request, 'briyani/briyani.html', {'briyani_list': briyani_list})