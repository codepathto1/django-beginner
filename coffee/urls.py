
from django.urls import path
from . import views

urlpatterns = [
   path("",views.coffee,name='all_coffee')
]