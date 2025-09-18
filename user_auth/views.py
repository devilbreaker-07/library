from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.urls import reverse
from .models import Member
from .forms import MemberForm

# Create your views here.


"""
       Login Render

"""

def login(request):
   if 'userId' in request.session:
       return redirect(reverse('home'))
   else:
       return render(request,'./user/form.html')
   


"""
          User Login 

"""



def sign_in(request):
    if request.session is not 'userId':    
        if request.method=='POST':
          userId=request.POST.get('userId')
          password=request.POST.get('password')
          
          userdetails=Member.objects.filter(userId=userId)
          if userId is not None and password is not None:
           if userdetails :
             
                request.session['userId']={'userId':userdetails[0].userId,
                                           'username':userdetails[0].username}

                return render(request,'home/base.html',{
                    'name':userdetails[0].username
                })

          return render(request,'user/form.html',{
              'message':'User Not Found '
          })

    return render(request,'user/form.html')
     










def sign_up(request):
   return render(request,'user/sign_up.html')




def sign_up_save(request):
    if request.method=='POST':
        username=request.POST.get('username')
        userid=request.POST.get('userId')
        password=request.POST.get('password')
        re_password=request.POST.get('repassword')

        if (
            username is not None and userid is not None and
            password is not None and re_password is not None
            ):

            if password == re_password:

             userdata= Member(userId=userid,password=password,username=username)

             userdata.save()
        

        return render(request,'user/form.html')




def logout(request):
    if 'userId' in  request.session:
        del request.session['userId']
        
    return render(request,'user/logout.html',{
        'message':'Thanks for spending some quality time with the web site today.'
        ,'heading':'Logged Out'
    })


























    # if request.method=='POST':
    #      name=request.POST.get('username',None)
    #      password=request.POST.get('password',None)
    #      if request.session.get(name,None) is  None:
    #          request.session[name]={'name':'KeerthiVasan','password':password}
    #          return render(request,'home/base.html',{'name':name})
    #      elif request.session[name] :
             
    #          return render(request,'home/base.html',{'name':name})
        
        #    sessionid=  request.session[name]={'name':name,'password':password}
        #  else:
        #      print('Done')
        
# return render(request,'home/base.html',{
#         'name':name
#     })
# 9tyhhvhjufmulsh1wbgl122vzlume0qp
# 9tyhhvhjufmulsh1wbgl122vzlume0qp

