from django.shortcuts import render, redirect
from .models import TBCars

# Create your views here.
def createcar(request):
    if request.method == 'POST':
        carname = request.POST.get('carName')
        carbrand = request.POST.get('carBrand')
        carmodel = request.POST.get('carModel')
        carprice = request.POST.get('carPrice')
        
        TBCars.objects.create(
            carname=carname,
            carbrand=carbrand,
            carmodel=carmodel,
            carprice=carprice
        )
        return redirect('readcar')
    return render(request, 'createcar.html')

# Read
def readcar(request):
    rows = TBCars.objects.all()
    return render(request, 'readcar.html', {'rows': rows})

# Update
def updatecar_form(request, car_id):
    car = TBCars.objects.get(id=car_id)
    return render(request, 'updatecar.html', {'car': car})

def updatecarsave(request):
    car_id = request.POST.get('carId')
    car = TBCars.objects.get(id=car_id)
    car.carname = request.POST.get('carName')
    car.carbrand = request.POST.get('carBrand')
    car.carmodel = request.POST.get('carModel')
    car.carprice = request.POST.get('carPrice')
    car.save()
    return redirect('readcar')

# Delete
def deletecar_form(request, car_id):
    car = TBCars.objects.get(id=car_id)
    return render(request, 'deletecar.html', {'car': car})

def deletecarsave(request):
    car_id = request.POST.get('carId')
    car = TBCars.objects.get(id=car_id)
    car.delete()
    return redirect('readcar')

# Search
def searchcar(request):
    rows = None
    keyword = ''
    if request.method == 'POST':
        keyword = request.POST.get('keyword', '')
        rows = TBCars.objects.filter(
            carname__icontains=keyword
        ) | TBCars.objects.filter(
            carbrand__icontains=keyword
        ) | TBCars.objects.filter(
            carmodel__icontains=keyword
        )
    return render(request, 'searchcar.html', {'rows': rows, 'keyword': keyword})
