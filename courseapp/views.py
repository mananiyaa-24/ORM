from django.shortcuts import render
from .models import CourseRegistration

def home(request):
    students = CourseRegistration.objects.all()
    return render(request, 'home.html', {'students': students})