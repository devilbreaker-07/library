from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.


def contact(request):
    if 'userId' in request.session: 
        return HttpResponse('Contact')
    
    return render(request,'user/form.html')

