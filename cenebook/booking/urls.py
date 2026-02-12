from django.urls import path
from django.contrib.auth import authenticate, login
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='root_home'),  
    path('home/', views.home, name='home'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.custom_login, name='login'),

    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
    path('movie/', views.movie_list, name='movie_list'),
    path('shows/<int:movie_id>/', views.show_list, name='show_list'),
    path('book/<int:show_id>/', views.book_seat, name='book_seat'),

    
    path('my_bookings/', views.my_bookings, name='my_bookings'),
    path('payment/<int:show_id>/', views.payment, name='payment'),
    path('payment-success/', views.payment_success, name='payment_success'),
]



