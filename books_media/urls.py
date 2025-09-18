from django.urls import path
from .views import (
                        book_index,
                        book_filter)



urlpatterns=[
    path('',book_index,name='books_media'),
    path('<str:book_author_name>/',book_filter,name='book_filter')
]