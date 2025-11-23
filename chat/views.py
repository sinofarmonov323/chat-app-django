from django.shortcuts import render

# Create your views here.

def ChatPageView(request):
    return render(request, "chat.html")
