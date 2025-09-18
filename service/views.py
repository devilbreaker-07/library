from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.


def services(request):
    
    if 'userId' in request.session: 
        return HttpResponse('Service')
    
    return render(request,'user/form.html')