from django.shortcuts import render

# Create your views here.


def omnitrix(request):
    return render(request, 'omnitrix.html')
