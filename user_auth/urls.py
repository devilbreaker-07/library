from django.urls import path
from .views import (
                    login,
                    sign_in,
                    sign_up,
                    sign_up_save,
                    logout
                    )
 



urlpatterns=[
    path('',login,name='empty'),
    path('login/',sign_in,name='sign_in') ,
    path('sign_up/',sign_up,name='sign_up'),
    path('sign_in/',sign_up_save,name='sign_up_save'),
    path('logout/',logout,name='logout_url')
 
]