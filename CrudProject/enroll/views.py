from django.shortcuts import render, get_object_or_404
from django.shortcuts import HttpResponseRedirect
from django.shortcuts import render
from .forms import StudentRegistration
from .models import User


# This function will add new data and show
def add_show(request):
    if request.method == 'POST':
        fm = StudentRegistration(request.POST)
        if fm.is_valid():
            name = fm.cleaned_data['name']
            email = fm.cleaned_data['email']
            password = fm.cleaned_data['password']
            reg = User(name=name, email=email, password=password)
            reg.save()
            fm = StudentRegistration()

    else:
        fm = StudentRegistration()
    student = User.objects.all()

    return render(request, 'enroll/addAndShow.html', {'form': fm, 'student': student})


# this function will delete data

def delete_data(request, id):
    if request.method == 'POST':
        pi = User.objects.get(pk=id)
        pi.delete()
    return HttpResponseRedirect('/')


def update_data(request, id):
    pi = get_object_or_404(User, pk=id)
    if request.method == 'POST':
        fm = StudentRegistration(request.POST, instance=pi)
        if fm.is_valid():
            fm.save()
    else:
        fm = StudentRegistration(instance=pi)

    return render(request, 'enroll/updateStudent.html', {'form': fm})
