from django.urls import path
from .views import *

urlpatterns = [
    path('', home, name='home'),
    path('about/', about, name='about'),
    path('support/', support, name='support'),
    path('booking/', booking, name='booking'),
    path('history/', history, name='history'),
    path('profile/', profile, name='profile'),
    path('login_/', login_view, name='login_'),
    path('register/', register, name='register'),
    path('logout_/', logout_, name='logout_'),
    path('cancel/<int:booking_id>/', cancel_booking, name='cancel_booking'),
]