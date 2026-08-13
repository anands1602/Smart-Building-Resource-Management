from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from datetime import datetime

from shopadmin.models import Building_model, Occup_Shop_dt, ServiceProvider, Advertise, Committee
from login.models import Clientmodel
from user.bookingforms import ShopBookingForm, ComplaintForm

from user.models import ShopBooking




# Create your views here.

def userhome(request):
    viewadvertisement = Advertise.objects.filter(Approval_status='approved').select_related('Building').all()

    context = {
        'list': viewadvertisement,

    }
    return render(request,'Homepage.html', context)

def Client_Building_View(request):
    context = {}
    context['list'] =Building_model.objects.filter(Is_active=True)
    return render(request, "Client_Building_View.html", context)

def Client_Building_View_More(request,buildid):
    context = {}
    context['list'] =Building_model.objects.filter(id=buildid)
    return render(request, "Client_Building_View_More.html", context)


# -------------------- Shop Views for Users --------------------

def user_shop_list(request, buildid):
    """Display list of all shops in a building for users."""
    context = {}
    building = get_object_or_404(Building_model, id=buildid)
    shops = Occup_Shop_dt.objects.filter(Building=building,Status='approved').prefetch_related('facilities').all()
    context['building'] = building
    context['shops'] = shops
    return render(request, "User_Shop_List.html", context)


def user_shop_details(request, shopid):
    """Display detailed information about a specific shop for users (read-only)."""
    context = {}
    shop = get_object_or_404(Occup_Shop_dt, id=shopid)
    context['shop'] = shop
    return render(request, "User_Shop_Details.html", context)


# @login_required(login_url='Login')
def shop_booking(request, shopid):
    """Handle shop booking request."""
    shop = get_object_or_404(Occup_Shop_dt, id=shopid)
    building = shop.Building

    # Check if user is a client
    try:
        client = Clientmodel.objects.get(Login=request.user)
    except Clientmodel.DoesNotExist:
        messages.error(request, 'You must be a registered client to book a shop.')
        return redirect('user_shop_details', shopid=shopid)

    # Check if shop is available for booking
    active_booking = ShopBooking.objects.filter(
        Shop=shop,
        Status__in=['approved']
    ).exists()

    if active_booking:
        messages.warning(request, 'This shop is already booked or pending approval.')
        return redirect('user_shop_details', shopid=shopid)

    if request.method == 'POST':
        form = ShopBookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.User = client
            booking.Shop = shop
            booking.Building = building
            booking.save()

            messages.success(
                request,
                'Your booking request has been submitted successfully! '
                'The admin will review your request and contact you shortly.'
            )
            return redirect('booking_confirmation', bookingid=booking.id)
    else:
        # Pre-fill form with client data if available
        initial_data = {
            'Full_name': f"{client.FirstName} {client.LastName}".strip(),
            'Email': client.Email,
            'Contact_no': client.MobileNumber,
        }
        form = ShopBookingForm(initial=initial_data)

    context = {
        'form': form,
        'shop': shop,
        'building': building,
    }
    return render(request, 'Shop_Booking.html', context)


# @login_required(login_url='Login')
def booking_confirmation(request, bookingid):
    """Display booking confirmation page."""
    booking = get_object_or_404(ShopBooking, id=bookingid)

    # Only allow user to view their own bookings
    try:
        client = Clientmodel.objects.get(Login=request.user)
        if booking.User != client and not request.user.is_staff:
            messages.error(request, 'You do not have permission to view this booking.')
            return redirect('user_shop_list', buildid=booking.Building.id)
    except Clientmodel.DoesNotExist:
        return redirect('Login')

    context = {
        'booking': booking,
    }
    return render(request, 'Booking_Confirmation.html', context)


# @login_required(login_url='Login')
def my_bookings(request):
    """Display all bookings for the logged-in user."""
    try:
        client = Clientmodel.objects.get(Login=request.user)
        bookings = ShopBooking.objects.filter(User=client).select_related('Shop', 'Building').order_by('-created_at')
    except Clientmodel.DoesNotExist:
        messages.error(request, 'You must be a registered client to view bookings.')
        return redirect('userhome')

    context = {
        'bookings': bookings,
    }
    return render(request, 'My_Bookings.html', context)


# @login_required(login_url='Login')
def cancel_booking(request, bookingid):
    """Cancel a booking request."""
    booking = get_object_or_404(ShopBooking, id=bookingid)

    # Only allow user to cancel their own bookings
    try:
        client = Clientmodel.objects.get(Login=request.user)
        if booking.User != client and not request.user.is_staff:
            messages.error(request, 'You do not have permission to cancel this booking.')
            return redirect('my_bookings')
    except Clientmodel.DoesNotExist:
        return redirect('Login')

    # Only allow cancellation of pending bookings
    if booking.Status != 'pending':
        messages.error(request, 'Only pending bookings can be cancelled.')
        return redirect('my_bookings')

    if request.method == 'POST':
        booking.Status = 'cancelled'
        booking.save()
        messages.success(request, 'Your booking has been cancelled successfully.')
        return redirect('my_bookings')

    context = {
        'page_type': 'cancel',
        'booking': booking,
    }
    return render(request, 'Shop_Booking_Combined.html', context)


# -------------------- Service Provider Views for Users --------------------

def user_service_providers(request, buildid):
    """Display list of all service providers for a building for users."""
    context = {}
    building = get_object_or_404(Building_model, id=buildid)
    service_providers = ServiceProvider.objects.filter(Building=building).select_related('Servicetype').all()
    context['building'] = building
    context['service_providers'] = service_providers
    return render(request, "User_Service_Providers.html", context)


# @login_required(login_url='Login')
def building_bookings(request, buildid):
    """Display all bookings for a specific building for the logged-in user."""
    building = get_object_or_404(Building_model, id=buildid)

    try:
        client = Clientmodel.objects.get(Login=request.user)
    except Clientmodel.DoesNotExist:
        messages.error(request, 'You must be a registered client to view bookings.')
        return redirect('Client_Building_View')

    # Get all bookings for this building by the current user
    bookings = ShopBooking.objects.filter(
        User=client,
        Building=building
    ).select_related('Shop').order_by('-created_at')

    context = {
        'building': building,
        'bookings': bookings,
    }
    return render(request, 'Building_Bookings.html', context)



def view_service_providers(request):
    """List all service_providers records."""
    serviceproviderview = ServiceProvider.objects.all()

    context = {
        'list': serviceproviderview,

    }
    return render(request, 'view_service_providers.html', context)


def view_advertisement(request):
    """List all view_advertisement records."""
    viewadvertisement = Advertise.objects.filter(Approval_status='approved').select_related('Building').all()

    context = {
        'list': viewadvertisement,

    }
    return render(request, 'view_advertisement.html', context)

def view_committee(request):
    """List all view_committee records."""
    viewcommittee = Committee.objects.all()

    context = {
        'list': viewcommittee,

    }
    return render(request, 'view_committee.html', context)

def add_complaint(request):
    from login.models import Clientmodel

    try:
        client = Clientmodel.objects.get(Login=request.user)
    except Clientmodel.DoesNotExist:
        messages.error(request, 'You must be a registered client to file a complaint.')
        return redirect('userhome')

    if request.method == 'POST':
        form = ComplaintForm(request.POST, user=request.user)
        if form.is_valid():
            complaint = form.save(commit=False)
            complaint.User = client
            # Auto-fill complaint date to today
            from datetime import date
            complaint.Compl_date = date.today()
            complaint.Status = 'New'
            complaint.save()
            messages.success(request, 'Your complaint has been submitted successfully. The shop admin will reply soon.')
            return redirect('add_complaint')
    else:
        initial_data = {
            'Email': client.Email,
        }
        form = ComplaintForm(initial=initial_data, user=request.user)

    return render(request, 'complaints.html', {'form': form})
