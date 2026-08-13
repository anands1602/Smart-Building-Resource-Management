from . import views
from django.urls import path

urlpatterns = [
path('', views.home1, name='home1'),
path('Builder_registration', views.Builder_registration, name='Builder_registration'),
path('Client_registration', views.Client_registration, name='Client_registration'),
path('login', views.login, name='login'),
path('logout_view', views.logout_view, name='logout_view'),









    ]
