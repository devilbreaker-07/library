from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from .models import Book
from django.template.loader import render_to_string
# Create your views here.


def book_index(request):
    if 'userId' in request.session: 
        return render(request,'book/base.html',{
        'title':'BOOKS & MEDIA'
    })  
    
    return render(request,'user/form.html')



def book_filter(request,book_author_name):
    if request.method=='GET':
    
       books=Book.objects.filter(bookname=  book_author_name , authorname=  book_author_name)
       print(book_author_name)
       html=render_to_string('book/includes/demo.html',{
        'title':'Demo'
    },request)
    return JsonResponse({'html':html})