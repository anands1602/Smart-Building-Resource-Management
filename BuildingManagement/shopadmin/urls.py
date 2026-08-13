from . import views
from django.urls import path

urlpatterns = [
    path('', views.shophome, name='shophome'),
    path('insert_Building/', views.insert_Building, name='insert_Building'),
    path('edit_Building/<int:Buildid>/', views.edit_Building, name='edit_Building'),
    path('delete_Building/<int:Buildid>/', views.delete_Building, name='delete_Building'),

    # Occup_Shop_dt urls

    path('insert_Occup_Shop/', views.insert_Occup_Shop, name='insert_Occup_Shop'),
    path('edit_Occup_Shop/<int:shopid>/', views.edit_Occup_Shop, name='edit_Occup_Shop'),
    path('delete_Occup_Shop/<int:shopid>/', views.delete_Occup_Shop, name='delete_Occup_Shop'),
    path('shop_details/<int:shopid>/', views.shop_details, name='shop_details'),


    # ServiceProvider urls
    path('list_service_providers', views.list_service_providers, name='list_service_providers'),
    path('insert_service_provider', views.insert_service_provider, name='insert_service_provider'),
    path('edit_service_provider/<int:provider_id>/', views.edit_service_provider, name='edit_service_provider'),
    path('delete_service_provider/<int:provider_id>/', views.delete_service_provider, name='delete_service_provider'),

    # Advertise urls
    path('list_advertises/', views.list_advertises, name='list_advertises'),
    path('insert_advertise/', views.insert_advertise, name='insert_advertise'),
    path('edit_advertise/<int:adv_id>/', views.edit_advertise, name='edit_advertise'),
    path('delete_advertise/<int:adv_id>/', views.delete_advertise, name='delete_advertise'),

    # Committee urls
    # path('list_committees/', views.list_committees, name='list_committees'),
    path('insert_committee/', views.insert_committee, name='insert_committee'),
    path('edit_committee/<int:committee_id>/', views.edit_committee, name='edit_committee'),
    path('delete_committee/<int:committee_id>/', views.delete_committee, name='delete_committee'),

    # ShopBooking Management urls (Staff Only)
    path('shopbooking_list', views.shopbooking_list, name='shopbooking_list'),
    path('shopbooking/<int:booking_id>/', views.shopbooking_detail, name='shopbooking_detail'),
    path('shopbooking/<int:booking_id>/approve/', views.shopbooking_approve, name='shopbooking_approve'),
    path('shopbooking/<int:booking_id>/reject/', views.shopbooking_reject, name='shopbooking_reject'),
    path('shopbooking/<int:booking_id>/cancel/', views.shopbooking_cancel, name='shopbooking_cancel'),
    path('shopbooking/<int:booking_id>/edit-notes/', views.shopbooking_edit_notes, name='shopbooking_edit_notes'),
    path('shopbooking/bulk/approve/', views.shopbooking_bulk_approve, name='shopbooking_bulk_approve'),
    path('shopbooking/bulk/reject/', views.shopbooking_bulk_reject, name='shopbooking_bulk_reject'),

    # Complaint Management urls
    path('complaint_list/', views.complaint_list, name='complaint_list'),
    path('complaint_detail/<int:complaint_id>/', views.complaint_detail, name='complaint_detail'),
]
