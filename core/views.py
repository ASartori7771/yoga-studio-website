from django.shortcuts import render
import requests
from django.conf import settings

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def programs(request):
    return render(request, 'programs.html')

def calendar(request):
    return render(request, 'calendar.html')


def contact(request):
    if request.method == "POST":
        payload = {
            "access_key": settings.WEB3FORMS_ACCESS_KEY,
            "name": request.POST["name"],
            "email": request.POST["email"],
            "subject": request.POST["subject"],
            "message": request.POST["message"],
        }

        response = requests.post("https://api.web3forms.com/submit", data=payload)
        data = response.json()

        print("WEB3FORMS RESPONSE:", data)  # debug

        if data.get("success"):
            return render(request, "contact_success.html")

    return render(request, "contact.html")