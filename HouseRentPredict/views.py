from django.http import HttpResponse
from django.shortcuts import render
from django.conf import settings
import pickle
import os

model_path = os.path.join(settings.BASE_DIR, "Model.pkl")
with open(model_path, "rb") as file:
    model = pickle.load(file)

def home(request):
    return HttpResponse("Home Page - Euphoria GenX")

def about(request):
    return HttpResponse("About Page - Euphoria GenX")

def contact(request):
    return HttpResponse("Contact Page - Euphoria GenX")

def base(request):
    pred = None
    if request.method == "POST":
        bhk = float(request.POST['bhk'])
        size = float(request.POST['size'])
        area = float(request.POST['area'])
        city = float(request.POST['city'])
        fstatus = float(request.POST['fstatus'])
        tenant = float(request.POST['tenant'])
        bathroom = float(request.POST['bathroom'])

        data = [[bhk,size,area,city,fstatus,tenant,bathroom]]
        model.predict(data)

        pred = model.predict(data)

    context = {
        "prediction" : pred
    }

    return render(request, "index.html", context)