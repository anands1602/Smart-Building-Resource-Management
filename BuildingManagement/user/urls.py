from . import views
from django.urls import path

urlpatterns = [
path('', views.userhome, name='userhome'),
path('Client_Building_View/', views.Client_Building_View, name='Client_Building_View'),
path('Client_Building_View_More/<int:buildid>/', views.Client_Building_View_More, name='Client_Building_View_More'),
path('user_shop_list/<int:buildid>/', views.user_shop_list, name='user_shop_list'),
path('user_shop_details/<int:shopid>/', views.user_shop_details, name='user_shop_details'),
path('user_service_providers/<int:buildid>/', views.user_service_providers, name='user_service_providers'),
path('shop_booking/<int:shopid>/', views.shop_booking, name='shop_booking'),
path('booking_confirmation/<int:bookingid>/', views.booking_confirmation, name='booking_confirmation'),
path('my_bookings/', views.my_bookings, name='my_bookings'),
path('cancel_booking/<int:bookingid>/', views.cancel_booking, name='cancel_booking'),
path('building_bookings/', views.building_bookings, name='building_bookings'),
path('view_service_providers/', views.view_service_providers, name='view_service_providers'),
path('view_advertisement/', views.view_advertisement, name='view_advertisement'),
path('view_committee/', views.view_committee, name='view_committee'),
path('add_complaint/', views.add_complaint, name='add_complaint'),
]
