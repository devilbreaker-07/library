from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.


def news(request):

    if 'userId' in request.session: 
        return HttpResponse('News')
    
    return render(request,'user/form.html')