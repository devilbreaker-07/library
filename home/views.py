from django.shortcuts import render
from django.http import JsonResponse,HttpResponse
# Create your views here.



def home(request):
  if 'userId' in request.session: 
    return render(request,'home/base.html',{
    'title':'Home'
  }) 
  return render(request,'user/form.html')




