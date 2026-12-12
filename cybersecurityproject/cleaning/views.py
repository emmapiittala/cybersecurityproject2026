from django.shortcuts import get_object_or_404, render
from django.http import HttpResponse, HttpResponseRedirect
from .models import Cleaning
from django.urls import reverse
from django.contrib.auth.decorators import login_required

@login_required
def index(request):
    latest_cleaning_list = Cleaning.objects.order_by('-date')
    context = {
        'latest_cleaning_list': latest_cleaning_list,
    }
    return render(request, 'cleaning/index.html', context)

@login_required
def detail(request, cleaning_id):
    cleaning = get_object_or_404(Cleaning, pk=cleaning_id)
    return render(request, 'cleaning/detail.html', {'cleaning': cleaning})

@login_required
def add(request):
    if request.method == "POST":
        title = request.POST['title']
        description = request.POST['description']
        date = request.POST['date']
        c = Cleaning(title=title,description=description, date=date, author=request.user)
        c.save()
        return HttpResponseRedirect(reverse("cleaning:index"))
    return render(request, 'cleaning/add.html')
    
@login_required
def delete(request, cleaning_id):
    if request.method == "POST":
        d = get_object_or_404(Cleaning, pk=cleaning_id)
        d.delete() ## if you want test fixed version comment out this line and uncomment the lines below
    ##    if request.user == d.author: ##<-- A01 Broken Access Control fixed
     ##       d.delete() ##<-- A01 Broken Access Control fixed
    return HttpResponseRedirect(reverse("cleaning:index"))