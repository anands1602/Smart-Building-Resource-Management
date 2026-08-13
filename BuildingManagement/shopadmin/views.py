from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.http import JsonResponse, HttpResponse
from datetime import datetime
from django.db.models import Count, Q
import django.utils.timezone

# use relative imports within the app
from .models import Building_model, Occup_Shop_dt, ServiceProvider, Advertise, Committee
from .shopadminforms import Building_forms, OccupShopForm, ServiceProviderForm, AdvertiseForm, CommitteeForm
from django.urls import reverse

from django.db.models import Max
from django.db import transaction, IntegrityError

from user.models import ShopBooking, ComplaintModel

from login.models import Buildermodel


# # Decorator to check if user is staff
# def staff_required(function):
#     """Decorator to check if user is staff member.
#
#     - If the user is not authenticated, redirect to the login page.
#     - If the user is authenticated but not staff, show an error and redirect to shophome.
#     - If user is staff, allow access.
#     """
#     def wrap(request, *args, **kwargs):
#         # If not authenticated -> send to login page
#         if not request.user.is_authenticated:
#             # redirect to the project's login view (name='login')
#             return redirect('login')
#         # If authenticated but not staff -> show message and go back to shop home
#         if not getattr(request.user, 'is_staff', False):
#             messages.error(request, 'You must be a staff member to access this page.')
#             return redirect('shophome')
#         # Staff member -> proceed
#         return function(request, *args, **kwargs)
#     return wrap
#
#
# # Create your views here.



def shophome(request):
    return render(request,'shophomepage.html')


def insert_Building(request):
    context = {}
    frm = Building_forms(request.POST or None, request.FILES or None)

    builder = Buildermodel.objects.get(Login=request.user)
    buliderid = builder.id


    if frm.is_valid():
        obj = frm.save(commit=False)
        obj.Builder = builder  # Assign the builder object directly, not a building
        obj.save()
        return HttpResponse("<script>alert('Building added successfully.'); window.location.href='/shopadmin/insert_Building';</script>")

    context['f'] = frm
    context['bid'] = buliderid
    context['list'] = Building_model.objects.all()
    return render(request, "Buildingname.html", context)


def edit_Building(request, Buildid):
    context = {}
    obj = get_object_or_404(Building_model, id=Buildid)
    frm = Building_forms(request.POST or None,request.FILES or None, instance=obj)
    if frm.is_valid():
        frm.save()
        return HttpResponse("<script>alert('Building edited successfully.'); window.location.href='/shopadmin/insert_Building';</script>")
    context['f'] = frm
    context['list'] = Building_model.objects.all()
    return render(request, "Buildingname.html", context)


def delete_Building(request, Buildid):
    obj = get_object_or_404(Building_model, id=Buildid)
    obj.delete()
    return redirect('insert_Building')


# -------------------- Occupancy Shop Views --------------------





def _assign_next_shop_no(instance):
    """Helper to compute next Shop_no for the given instance (within its Building)."""
    building = instance.Building
    qs = Occup_Shop_dt.objects
    if building is not None:
        qs = qs.filter(Building=building)
    else:
        qs = qs.filter(Building__isnull=True)
    # exclude current instance
    if instance.pk:
        qs = qs.exclude(pk=instance.pk)
    max_no = qs.aggregate(Max('Shop_no'))['Shop_no__max'] or 0
    return (max_no or 0) + 1


def insert_Occup_Shop(request):
    """Create a new Occup_Shop_dt record with auto-generated Shop_no."""
    context = {}
    frm = OccupShopForm(request.POST or None)
    if frm.is_valid():
        obj = frm.save(commit=False)

        # Generate Shop_no and attempt save with retries to handle race conditions
        attempts = 0
        while True:
            if not obj.Shop_no:
                obj.Shop_no = _assign_next_shop_no(obj)
            try:
                with transaction.atomic():
                    obj.save()
                    # Save many-to-many relationships (facilities)
                    frm.save_m2m()
                break
            except IntegrityError:
                # likely a unique constraint collision; retry
                attempts += 1
                if attempts >= 5:
                    frm.add_error(None, 'Unable to assign a unique shop number right now. Please try again.')
                    context['f'] = frm
                    context['list'] = Occup_Shop_dt.objects.prefetch_related('facilities').all()
                    context['edit_id'] = None
                    return render(request, 'Shop_Occupied.html', context)
                obj.Shop_no = None
                continue

        return redirect('insert_Occup_Shop')
    context['f'] = frm
    context['list'] = Occup_Shop_dt.objects.prefetch_related('facilities').all()
    context['edit_id'] = None
    return render(request, 'Shop_Occupied.html', context)


def edit_Occup_Shop(request, shopid):
    """Edit an existing Occup_Shop_dt record."""
    context = {}
    obj = get_object_or_404(Occup_Shop_dt, id=shopid)
    frm = OccupShopForm(request.POST or None, instance=obj)
    if frm.is_valid():
        obj = frm.save(commit=False)
        # If Shop_no is blank for some reason (or building changed and Shop_no None), assign one
        if not obj.Shop_no:
            attempts = 0
            while True:
                if not obj.Shop_no:
                    obj.Shop_no = _assign_next_shop_no(obj)
                try:
                    with transaction.atomic():
                        obj.save()
                        # Save many-to-many relationships (facilities)
                        frm.save_m2m()
                    break
                except IntegrityError:
                    attempts += 1
                    if attempts >= 5:
                        frm.add_error(None, 'Unable to assign a unique shop number right now. Please try again.')
                        context['f'] = frm
                        context['list'] = Occup_Shop_dt.objects.prefetch_related('facilities').all()
                        context['edit_id'] = shopid
                        return render(request, 'Shop_Occupied.html', context)
                    obj.Shop_no = None
                    continue
        else:
            with transaction.atomic():
                obj.save()
                # Save many-to-many relationships (facilities)
                frm.save_m2m()
        return redirect('insert_Occup_Shop')
    context['f'] = frm
    context['list'] = Occup_Shop_dt.objects.prefetch_related('facilities').all()
    context['edit_id'] = shopid
    return render(request, 'Shop_Occupied.html', context)


def delete_Occup_Shop(request, shopid):
    obj = get_object_or_404(Occup_Shop_dt, id=shopid)
    obj.delete()
    return redirect('insert_Occup_Shop')


def shop_details(request, shopid):
    """Display detailed information about a specific occupied shop."""
    context = {}
    shop = get_object_or_404(Occup_Shop_dt, id=shopid)
    context['shop'] = shop
    return render(request, 'Shop_Details.html', context)


# -------------------- Service Provider Views --------------------


def list_service_providers(request):
    """List all service provider records."""
    context = {
        'list': ServiceProvider.objects.select_related('Building', 'Servicetype').all()
    }
    return render(request, 'Service_Provider.html', context)


def insert_service_provider(request):
    """Create a new Service Provider record."""
    context = {}
    frm = ServiceProviderForm(request.POST or None)
    if frm.is_valid():
        frm.save()
        return redirect('list_service_providers')
    context['f'] = frm
    context['list'] = ServiceProvider.objects.all()
    return render(request, 'Service_Provider.html', context)


def edit_service_provider(request, provider_id):
    """Edit an existing Service Provider record."""
    context = {}
    obj = get_object_or_404(ServiceProvider, id=provider_id)
    frm = ServiceProviderForm(request.POST or None, instance=obj)
    if frm.is_valid():
        frm.save()
        return redirect('list_service_providers')
    context['f'] = frm
    context['list'] = ServiceProvider.objects.all()
    return render(request, 'Service_Provider.html', context)


def delete_service_provider(request, provider_id):
    """Delete a Service Provider record."""
    obj = get_object_or_404(ServiceProvider, id=provider_id)
    obj.delete()
    return redirect('list_service_providers')

# -------------------- Advertise Views --------------------


def list_advertises(request):
    """List all advertise records."""
    adverts = Advertise.objects.select_related('Shop', 'Building').all()
    frm = AdvertiseForm()
    context = {
        'list': adverts,
        'f': frm,
        'form_action': reverse('insert_advertise'),
        'edit_id': None,
    }
    return render(request, 'Advertise.html', context)


def insert_advertise(request):
    """Create a new Advertise record."""
    context = {}
    frm = AdvertiseForm(request.POST or None, request.FILES or None)
    if frm.is_valid():
        frm.save()
        messages.success(request, 'Advertise saved successfully.')
        return redirect('list_advertises')
    else:
        if request.method == 'POST':
            # helpful debug info for developer: print form errors to console
            print('AdvertiseForm errors on insert:', frm.errors)
            messages.error(request, 'Please fix the highlighted errors and submit again.')
    adverts = Advertise.objects.select_related('Shop', 'Building').all()
    context['f'] = frm
    context['list'] = adverts
    context['form_action'] = reverse('insert_advertise')
    context['edit_id'] = None
    return render(request, 'Advertise.html', context)


def edit_advertise(request, adv_id):
    """Edit an existing Advertise record."""
    context = {}
    obj = get_object_or_404(Advertise, pk=adv_id)

    # Check if advertisement is approved - prevent editing
    if obj.Approval_status == 'approved':
        messages.error(request, 'Approved advertisements cannot be edited.')
        return redirect('list_advertises')

    frm = AdvertiseForm(request.POST or None, instance=obj, files=request.FILES or None)
    if frm.is_valid():
        frm.save()
        messages.success(request, 'Advertise updated successfully.')
        return redirect('list_advertises')
    else:
        if request.method == 'POST':
            print('AdvertiseForm errors on edit:', frm.errors)
            messages.error(request, 'Please fix the highlighted errors and submit again.')
    adverts = Advertise.objects.select_related('Shop', 'Building').all()
    context['f'] = frm
    context['list'] = adverts
    context['form_action'] = reverse('edit_advertise', args=[adv_id])
    context['edit_id'] = adv_id
    return render(request, 'Advertise.html', context)


def delete_advertise(request, adv_id):
    """Delete an Advertise record."""
    obj = get_object_or_404(Advertise, pk=adv_id)

    # Check if advertisement is approved - prevent deletion
    if obj.Approval_status == 'approved':
        messages.error(request, 'Approved advertisements cannot be deleted.')
        return redirect('list_advertises')

    obj.delete()
    messages.success(request, 'Advertisement deleted successfully.')
    return redirect('list_advertises')

# -------------------- Committee Views --------------------


# def list_committees(request):
#     """List all committee records."""
#     context = {
#         'list': Committee.objects.select_related('Building').all()
#     }
#     return render(request, 'Committee.html', context)


def insert_committee(request):
    """Create a new Committee record."""
    context = {}
    frm = CommitteeForm(request.POST or None)
    if frm.is_valid():
        frm.save()
        messages.success(request, 'Committee saved successfully.')
        return redirect('insert_committee')
    else:
        if request.method == 'POST':
            print('CommitteeForm errors on insert:', frm.errors)
            messages.error(request, 'Please fix the highlighted errors and submit again.')
    committees = Committee.objects.select_related('Building').all()
    context['f'] = frm
    context['list'] = committees
    # context['form_action'] = reverse('insert_committee')
    # context['edit_id'] = None
    return render(request, 'Committee.html', context)


def edit_committee(request, committee_id):
    """Edit an existing Committee record."""
    context = {}
    obj = get_object_or_404(Committee, pk=committee_id)
    frm = CommitteeForm(request.POST or None, instance=obj)
    if frm.is_valid():
        frm.save()
        messages.success(request, 'Committee updated successfully.')
        return redirect('insert_committee')
    else:
        if request.method == 'POST':
            print('CommitteeForm errors on edit:', frm.errors)
            messages.error(request, 'Please fix the highlighted errors and submit again.')
    committees = Committee.objects.select_related('Building').all()
    context['f'] = frm
    context['list'] = committees
    # context['form_action'] = reverse('edit_committee', args=[committee_id])
    # context['edit_id'] = committee_id
    return render(request, 'Committee.html', context)


def delete_committee(request, committee_id):
    """Delete a Committee record."""
    obj = get_object_or_404(Committee, pk=committee_id)
    obj.delete()
    messages.success(request, 'Committee deleted successfully.')
    return redirect('insert_committee')


# ==================== ShopBooking Management Views ====================

# @staff_required
def shopbooking_list(request):
    """Display list of all shop bookings for staff review."""
    # Get filter parameters
    status_filter = request.GET.get('status', 'all')
    building_filter = request.GET.get('building', 'all')
    search_query = request.GET.get('search', '')

    # Base queryset
    bookings = ShopBooking.objects.select_related('Shop', 'Building', 'User').order_by('-created_at')

    # Apply status filter
    if status_filter and status_filter != 'all':
        bookings = bookings.filter(Status=status_filter)

    # Apply building filter
    if building_filter and building_filter != 'all':
        bookings = bookings.filter(Building_id=building_filter)

    # Apply search filter
    if search_query:
        bookings = bookings.filter(
            Q(Full_name__icontains=search_query) |
            Q(Email__icontains=search_query) |
            Q(Contact_no__icontains=search_query) |
            Q(Company_name__icontains=search_query)
        )

    # Get statistics
    stats = {
        'total': ShopBooking.objects.count(),
        'pending': ShopBooking.objects.filter(Status='pending').count(),
        'approved': ShopBooking.objects.filter(Status='approved').count(),
        'rejected': ShopBooking.objects.filter(Status='rejected').count(),
        'cancelled': ShopBooking.objects.filter(Status='cancelled').count(),
    }

    # Get buildings for filter
    buildings = Building_model.objects.all()

    context = {
        'bookings': bookings,
        'buildings': buildings,
        'status_filter': status_filter,
        'building_filter': building_filter,
        'search_query': search_query,
        'stats': stats,
    }

    return render(request, 'ShopBooking_List.html', context)


# @staff_required
def shopbooking_detail(request, booking_id):
    """Display detailed view of a single shop booking."""
    booking = get_object_or_404(ShopBooking, id=booking_id)

    context = {
        'booking': booking,
        'booking_reference': f"#BK{booking.id}-{booking.created_at.strftime('%Y%m%d')}",
    }

    return render(request, 'ShopBooking_Detail.html', context)


# @staff_required
def shopbooking_approve(request, booking_id):
    """Approve a pending shop booking."""
    booking = get_object_or_404(ShopBooking, id=booking_id)

    # Only pending bookings can be approved
    if booking.Status != 'pending':
        messages.error(request, 'Only pending bookings can be approved.')
        return redirect('shopbooking_list')

    if request.method == 'POST':
        # Get admin notes from form if provided
        admin_notes = request.POST.get('admin_notes', '').strip()

        # Update booking status
        booking.Status = 'approved'
        booking.approved_at = datetime.now()

        if admin_notes:
            booking.Admin_notes = (booking.Admin_notes or '') + f"\n[APPROVED by {request.user.username} on {datetime.now().strftime('%Y-%m-%d %H:%M')}]: {admin_notes}"
        else:
            booking.Admin_notes = (booking.Admin_notes or '') + f"\n[APPROVED by {request.user.username} on {datetime.now().strftime('%Y-%m-%d %H:%M')}]"

        booking.save()

        messages.success(request, f'Booking #{booking.id} has been approved successfully.')
        return redirect('shopbooking_list')

    context = {
        'booking': booking,
        'action': 'approve',
        'booking_reference': f"#BK{booking.id}-{booking.created_at.strftime('%Y%m%d')}",
    }

    return render(request, 'ShopBooking_Action.html', context)


# @staff_required
def shopbooking_reject(request, booking_id):
    """Reject a pending shop booking."""
    booking = get_object_or_404(ShopBooking, id=booking_id)

    # Only pending bookings can be rejected
    if booking.Status != 'pending':
        messages.error(request, 'Only pending bookings can be rejected.')
        return redirect('shopbooking_list')

    if request.method == 'POST':
        # Get rejection reason from form
        reason = request.POST.get('reason', '').strip()

        if not reason:
            messages.error(request, 'Please provide a reason for rejection.')
            context = {
                'booking': booking,
                'action': 'reject',
                'booking_reference': f"#BK{booking.id}-{booking.created_at.strftime('%Y%m%d')}",
            }
            return render(request, 'ShopBooking_Action.html', context)

        # Update booking status
        booking.Status = 'rejected'
        booking.Admin_notes = (booking.Admin_notes or '') + f"\n[REJECTED by {request.user.username} on {datetime.now().strftime('%Y-%m-%d %H:%M')}]: {reason}"

        booking.save()

        messages.success(request, f'Booking #{booking.id} has been rejected.')
        return redirect('shopbooking_list')

    context = {
        'booking': booking,
        'action': 'reject',
        'booking_reference': f"#BK{booking.id}-{booking.created_at.strftime('%Y%m%d')}",
    }

    return render(request, 'ShopBooking_Action.html', context)


# @staff_required
def shopbooking_cancel(request, booking_id):
    """Cancel a shop booking (pending or approved)."""
    booking = get_object_or_404(ShopBooking, id=booking_id)

    # Only pending or approved bookings can be cancelled
    if booking.Status not in ['pending', 'approved']:
        messages.error(request, 'Only pending or approved bookings can be cancelled.')
        return redirect('shopbooking_list')

    if request.method == 'POST':
        # Get cancellation reason from form
        reason = request.POST.get('reason', '').strip()

        if not reason:
            messages.error(request, 'Please provide a reason for cancellation.')
            context = {
                'booking': booking,
                'action': 'cancel',
                'booking_reference': f"#BK{booking.id}-{booking.created_at.strftime('%Y%m%d')}",
            }
            return render(request, 'ShopBooking_Action.html', context)

        # Update booking status
        previous_status = booking.Status
        booking.Status = 'cancelled'
        booking.Admin_notes = (booking.Admin_notes or '') + f"\n[CANCELLED by {request.user.username} on {datetime.now().strftime('%Y-%m-%d %H:%M')} (was {previous_status})]: {reason}"

        booking.save()

        messages.success(request, f'Booking #{booking.id} has been cancelled.')
        return redirect('shopbooking_list')

    context = {
        'booking': booking,
        'action': 'cancel',
        'booking_reference': f"#BK{booking.id}-{booking.created_at.strftime('%Y%m%d')}",
    }

    return render(request, 'ShopBooking_Action.html', context)


# @staff_required
def shopbooking_bulk_approve(request):
    """Bulk approve multiple pending bookings."""
    if request.method == 'POST':
        booking_ids = request.POST.getlist('booking_ids')

        if not booking_ids:
            messages.error(request, 'Please select at least one booking to approve.')
            return redirect('shopbooking_list')

        # Approve all selected pending bookings
        bookings = ShopBooking.objects.filter(
            id__in=booking_ids,
            Status='pending'
        )

        count = 0
        for booking in bookings:
            booking.Status = 'approved'
            booking.approved_at = datetime.now()
            booking.Admin_notes = (booking.Admin_notes or '') + f"\n[BULK APPROVED by {request.user.username} on {datetime.now().strftime('%Y-%m-%d %H:%M')}]"
            booking.save()
            count += 1

        messages.success(request, f'{count} booking(s) have been approved successfully.')
        return redirect('shopbooking_list')

    return redirect('shopbooking_list')


# @staff_required
def shopbooking_bulk_reject(request):
    """Bulk reject multiple pending bookings."""
    if request.method == 'POST':
        booking_ids = request.POST.getlist('booking_ids')
        reason = request.POST.get('reason', 'Admin rejected').strip()

        if not booking_ids:
            messages.error(request, 'Please select at least one booking to reject.')
            return redirect('shopbooking_list')

        # Reject all selected pending bookings
        bookings = ShopBooking.objects.filter(
            id__in=booking_ids,
            Status='pending'
        )

        count = 0
        for booking in bookings:
            booking.Status = 'rejected'
            booking.Admin_notes = (booking.Admin_notes or '') + f"\n[BULK REJECTED by {request.user.username} on {datetime.now().strftime('%Y-%m-%d %H:%M')}]: {reason}"
            booking.save()
            count += 1

        messages.success(request, f'{count} booking(s) have been rejected.')
        return redirect('shopbooking_list')

    return redirect('shopbooking_list')


# @staff_required
def shopbooking_edit_notes(request, booking_id):
    """Edit admin notes for a booking."""
    booking = get_object_or_404(ShopBooking, id=booking_id)

    if request.method == 'POST':
        new_notes = request.POST.get('admin_notes', '').strip()

        # Append to existing notes with timestamp
        if new_notes:
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M')
            note_entry = f"\n[{request.user.username} - {timestamp}]: {new_notes}"
            booking.Admin_notes = (booking.Admin_notes or '') + note_entry
            booking.save()

            messages.success(request, 'Admin notes updated successfully.')
        else:
            messages.warning(request, 'Please enter some notes.')

        return redirect('shopbooking_detail', booking_id=booking_id)

    context = {
        'booking': booking,
        'booking_reference': f"#BK{booking.id}-{booking.created_at.strftime('%Y%m%d')}",
    }

    return render(request, 'ShopBooking_EditNotes.html', context)


# ==================== Complaint Management Views ====================

@login_required
def complaint_list(request):
    """List all complaints for shops managed by this admin."""
    # Get all shops managed by this shopadmin
    shops = Occup_Shop_dt.objects.all()  # Adjust if you have shop admin permissions

    # Get all complaints for these shops
    complaints = ComplaintModel.objects.filter(Shop__in=shops).order_by('-Compl_date')

    # Filter by status if provided
    status_filter = request.GET.get('status', '')
    if status_filter:
        complaints = complaints.filter(Status=status_filter)

    context = {
        'complaints': complaints,
        'complaint': None,  # No single complaint in list view
        'status_filter': status_filter,
        # 'status_choices': ComplaintModel.STATUS_CHOICES,
    }

    return render(request, 'ShopAdmin_Complaint_List.html', context)


@login_required
def complaint_detail(request, complaint_id):
    """View complaint detail and reply to it."""
    complaint = get_object_or_404(ComplaintModel, id=complaint_id)

    # Mark as read if not already
    if complaint.Status == 'New':
        complaint.Status = 'Read'
        complaint.save()

    if request.method == 'POST':
        reply_text = request.POST.get('reply', '').strip()

        if reply_text:
            complaint.Reply = reply_text
            complaint.Reply_date = django.utils.timezone.now().date()
            complaint.Status = 'Resolved'
            complaint.save()

            messages.success(request, 'Your reply has been submitted successfully.')
            return redirect('complaint_list')
        else:
            messages.warning(request, 'Please enter a reply.')

    context = {
        'complaint': complaint,
        'complaints': [],  # Empty list in detail view
        # 'status_choices': ComplaintModel.STATUS_CHOICES,
    }

    return render(request, 'ShopAdmin_Complaint_List.html', context)
