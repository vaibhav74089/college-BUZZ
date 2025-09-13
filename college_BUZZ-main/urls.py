
from django.contrib import admin
from django.urls import path
from .views import register, signup, login, login_user, dashboard
from django.http import JsonResponse, HttpResponse

def homePage(request):
    return HttpResponse('<h1>I am home page</h1>')




urlpatterns = [
   path('', homePage ),
   path('signup/',signup), #signup html page
   path('login/',login), #login hmtl page
   path('dashboard/',dashboard),
   path('register/', register ),
   path('loguser/', login_user )

]

# http://localhost:8000/accounts/dashboard

