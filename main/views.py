from django.shortcuts import render

cars = [
    {
        'id': 1,
        'nomi': 'Cobalt',
        'brand': 'Chevrolet',
        'yili': 2022,
        'rang': 'oq'
    },
    {
        'id': 2,
        'nomi': 'Malibu',
        'brand': 'Chevrolet',
        'yili': 2023,
        'rang': 'qora'
    },
    {
        'id': 3,
        'nomi': 'Camry',
        'brand': 'Toyota',
        'yili': 2021,
        'rang': 'kulrang'
    },
    {
        'id': 4,
        'nomi': 'K5',
        'brand': 'Kia',
        'yili': 2024,
        'rang': 'kok'
    }
]


def ret_cars(request):
    context = {
        'cars':cars,
    }
    return render(request,'index.html',context)

def car_detail(request,id):
    car = None

    for i in cars:
        if i['id'] == id:
            car = i
    context = {
        'car': car,
    }
    return render(request,'car_detail.html',context)

def about(request):
    return render(request,'about.html')