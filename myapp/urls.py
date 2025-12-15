from django.urls import path
from .views import index,about,contact,car,blog,login,register,logout,book_car,my_bookings,dashboard

urlpatterns = [
    path('',index,name='index'),
    path('about/',about,name='about'),
    path('contact/',contact,name='contact'),
    path('car/',car,name='car'),
    path('blog/',blog,name='blog'),
    path('login/',login,name='login'),
    path('register/',register,name='register'),
    path('logout/',logout,name='logout'),
    path('dashboard/',dashboard,name='dashboard'),
    path('car/<int:car_id>/book/',book_car,name='book_car'),
    path('my-bookings/',my_bookings,name='my_bookings'),
]
