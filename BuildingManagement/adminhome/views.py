from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .adminhomeforms import Country_form, State_form, City_form, Area_form, Buildingtype_form, Service_form, \
    Facility_form
from .models import Country_model, State_model, City_model, Area_model, Buildingtype_model, Service_model, \
    Facility_model
from shopadmin.models import Building_model , Occup_Shop_dt, Advertise


# Create your views here.

def home(request):
    return render(request,'adminheader.html')
    # return HttpResponse("Hello<br>"
    #                     "<a href='insert_country'> Country</a><br>"
    #                     "<a href='insert_state'>State</a><br>"
    #                      "<a href='insert_City'>City</a><br>"
    #                     "<a href='insert_Area'> Area</a><br>"
    #                     "<a href='insert_Buildingtype'> Buildingtype</a><br>"
    #                     "<a href='insert_Service'> Servicetype</a><br>"
    #                     "<a href='insert_Facility'> Facility</a><br>")










def insert_country(request):
    context = {}
    frm =Country_form(request.POST or None)
    if frm.is_valid():
        frm.save()
        return redirect(insert_country)
    context['f'] = frm
    context['list'] =Country_model.objects.all()
    return render(request, "Country.html", context)

def edit_Country(request, cid):
    context = {}
    obj = get_object_or_404(Country_model, id=cid)
    frm = Country_form(request.POST or None, instance=obj)
    if frm.is_valid():
        frm.save()
        return redirect(insert_country)
    context['f'] = frm
    context['list'] = Country_model.objects.all()
    return render(request, "Country.html", context)

def delete_Country(request, cid):
    context = {}
    obj = get_object_or_404(Country_model, id=cid)
    obj.delete()
    return redirect(insert_country)

def insert_state(request):
    context = {}
    frm =State_form(request.POST or None)
    if frm.is_valid():
        frm.save()
        return redirect(insert_state)
    context['f'] = frm
    context['list'] =State_model.objects.all()
    return render(request, "State.html", context)

def edit_State(request, sid):
    context = {}
    obj = get_object_or_404(State_model, id=sid)
    frm = State_form(request.POST or None, instance=obj)
    if frm.is_valid():
        frm.save()
        return redirect(insert_state)
    context['f'] = frm
    context['list'] = State_model.objects.all()
    return render(request, "State.html", context)

def delete_State(request, sid):
    context = {}
    obj = get_object_or_404(State_model, id=sid)
    obj.delete()
    return redirect(insert_state)

def insert_City(request):
    context = {}
    frm =City_form(request.POST or None)
    if frm.is_valid():
        frm.save()
        return redirect(insert_City)
    context['f'] = frm
    context['list'] =City_model.objects.all()
    return render(request, "City.html", context)

def edit_City(request, Cityid):
    context = {}
    obj = get_object_or_404(City_model, id=Cityid)
    frm = City_form(request.POST or None, instance=obj)
    if frm.is_valid():
        frm.save()
        return redirect(insert_City)
    context['f'] = frm
    context['list'] = City_model.objects.all()
    return render(request, "City.html", context)

def delete_City(request, Cityid):
    context = {}
    obj = get_object_or_404(City_model, id=Cityid)
    obj.delete()
    return redirect(insert_City)


def insert_Area(request):
    context = {}
    frm =Area_form(request.POST or None)
    if frm.is_valid():
        frm.save()
        return redirect(insert_Area)
    context['f'] = frm
    context['list'] =Area_model.objects.all()
    return render(request, "Area.html", context)

def edit_Area(request, Areaid):
    context = {}
    obj = get_object_or_404(Area_model, id=Areaid)
    frm = Area_form(request.POST or None, instance=obj)
    if frm.is_valid():
        frm.save()
        return redirect(insert_Area)
    context['f'] = frm
    context['list'] = Area_model.objects.all()
    return render(request, "Area.html", context)

def delete_Area(request, Areaid):
    context = {}
    obj = get_object_or_404(Area_model, id=Areaid)
    obj.delete()
    return redirect(insert_Area)


# Buildingtype funtion:
def insert_Buildingtype(request):
    context = {}
    frm =Buildingtype_form(request.POST or None)
    if frm.is_valid():
        frm.save()
        return redirect(insert_Buildingtype)
    context['f'] = frm
    context['list'] =Buildingtype_model.objects.all()
    return render(request, "Buildingtype.html", context)

def edit_Buildingtype(request, Buildid):
    context = {}
    obj = get_object_or_404(Buildingtype_model, id=Buildid)
    frm = Buildingtype_form(request.POST or None, instance=obj)
    if frm.is_valid():
        frm.save()
        return redirect(insert_Buildingtype)
    context['f'] = frm
    context['list'] = Buildingtype_model.objects.all()
    return render(request, "Buildingtype.html", context)

def delete_Buildingtype(request, Buildid):
    context = {}
    obj = get_object_or_404(Buildingtype_model, id=Buildid)
    obj.delete()
    return redirect(insert_Buildingtype)

def insert_Service(request):
    context = {}
    frm =Service_form(request.POST or None)
    if frm.is_valid():
        frm.save()
        return redirect(insert_Service)
    context['f'] = frm
    context['list'] =Service_model.objects.all()
    return render(request, "Service.html", context)

def edit_Service(request, Serviceid):
    context = {}
    obj = get_object_or_404(Service_model, id=Serviceid)
    frm = Service_form(request.POST or None, instance=obj)
    if frm.is_valid():
        frm.save()
        return redirect(insert_Service)
    context['f'] = frm
    context['list'] = Service_model.objects.all()
    return render(request, "Service.html", context)

def delete_Service(request, Serviceid):
    context = {}
    obj = get_object_or_404(Service_model, id=Serviceid)
    obj.delete()
    return redirect(insert_Service)

def insert_Facility(request):
    context = {}
    frm =Facility_form(request.POST or None)
    if frm.is_valid():
        frm.save()
        return redirect(insert_Facility)
    context['f'] = frm
    context['list'] =Facility_model.objects.all()
    return render(request, "Facility.html", context)

def edit_Facility(request, Facilityid):
    context = {}
    obj = get_object_or_404(Facility_model, id=Facilityid)
    frm = Facility_form(request.POST or None, instance=obj)
    if frm.is_valid():
        frm.save()
        return redirect(insert_Facility)
    context['f'] = frm
    context['list'] = Facility_model.objects.all()
    return render(request, "Facility.html", context)

def delete_Facility(request, Facilityid):
    context = {}
    obj = get_object_or_404(Facility_model, id=Facilityid)
    obj.delete()
    return redirect(insert_Facility)

    #Building approval funtion:
def building_approval_list(request):
    context = {}
    context['list'] = Building_model.objects.select_related('Building_type', 'Builder').all().order_by('-id')
    return render(request, 'Admin_Building_Approval.html', context)


def approve_building(request, buildid):
    obj = get_object_or_404(Building_model, id=buildid)
    obj.Is_active = True
    obj.save(update_fields=['Is_active'])
    return redirect('building_approval_list')


def reject_building(request, buildid):
    obj = get_object_or_404(Building_model, id=buildid)
    obj.Is_active = False
    obj.save(update_fields=['Is_active'])
    return redirect('building_approval_list')


 #Shop approval function:

def shops_by_building(request, buildid):
    building = get_object_or_404(Building_model, id=buildid)
    context = {
        'list': Occup_Shop_dt.objects.select_related('Building').prefetch_related('facilities').filter(Building_id=buildid).order_by('-id'),
        'current_building': building,
    }
    return render(request, 'Admin_Shop_Approval.html', context)

def approve_shop(request, shopid):
    obj = get_object_or_404(Occup_Shop_dt, id=shopid)
    obj.Status = 'approved'
    obj.save(update_fields=['Status'])
    return HttpResponse("<script>alert('Shop \"" + str(obj.Shop_holder_name) + "\" has been Approved successfully.'); window.location.href='/adminhome/building_approval_list/';</script>")

def reject_shop(request, shopid):
    obj = get_object_or_404(Occup_Shop_dt, id=shopid)
    obj.Status = 'rejected'
    obj.save(update_fields=['Status'])
    return HttpResponse("<script>alert('Shop \"" + str(obj.Shop_holder_name) + "\" has been Rejected.'); window.location.href='/adminhome/building_approval_list/';</script>")


# Advertisement approval function:
def advertisement_approval_list(request):
    context = {}
    context['list'] = Advertise.objects.select_related('Shop', 'Building').all().order_by('-id')
    return render(request, 'Admin_Advertisement_Approval.html', context)


def approve_advertisement(request, adid):
    obj = get_object_or_404(Advertise, id=adid)

    # Check if already approved or rejected
    if obj.Approval_status == 'approved':
        return HttpResponse("<script>alert('This advertisement is already approved.'); window.location.href='/adminhome/advertisement_approval_list/';</script>")

    obj.Approval_status = 'approved'
    obj.Is_active = True
    obj.save(update_fields=['Approval_status', 'Is_active'])
    return HttpResponse("<script>alert('Advertisement \"" + str(obj.Advertise_name) + "\" has been Approved successfully.'); window.location.href='/adminhome/advertisement_approval_list/';</script>")


def reject_advertisement(request, adid):
    obj = get_object_or_404(Advertise, id=adid)

    # Check if already rejected
    if obj.Approval_status == 'rejected':
        return HttpResponse("<script>alert('This advertisement is already rejected.'); window.location.href='/adminhome/advertisement_approval_list/';</script>")

    obj.Approval_status = 'rejected'
    obj.Is_active = False
    obj.save(update_fields=['Approval_status', 'Is_active'])
    return HttpResponse("<script>alert('Advertisement \"" + str(obj.Advertise_name) + "\" has been Rejected.'); window.location.href='/adminhome/advertisement_approval_list/';</script>")


# ═══ Complaint Management Views ═══

def complaints_list(request):
    """Admin view to see all complaints from all users"""
    from user.models import ComplaintModel

    # Get filter parameter
    status_filter = request.GET.get('status', 'all')

    # Base queryset
    complaints = ComplaintModel.objects.select_related('User', 'Shop', 'Shop__Building').order_by('-Compl_date')

    # Apply status filter
    if status_filter != 'all':
        complaints = complaints.filter(Status=status_filter)

    context = {
        'complaints': complaints,
        'status_filter': status_filter,
        'statuses': ['New', 'Read', 'In Progress', 'Resolved'],
    }
    return render(request, 'admin_complaints.html', context)


def complaint_detail(request, complaint_id):
    """Admin view complaint details and manage replies"""
    from user.models import ComplaintModel

    complaint = get_object_or_404(ComplaintModel, id=complaint_id)

    if request.method == 'POST':
        # Mark as read when viewed
        if complaint.Status == 'New':
            complaint.Status = 'Read'
            complaint.save(update_fields=['Status'])

        # Update status if provided
        new_status = request.POST.get('status')
        if new_status and new_status in ['New', 'Read', 'In Progress', 'Resolved']:
            complaint.Status = new_status
            complaint.save(update_fields=['Status'])

        messages.success(request, f'Complaint status updated to {complaint.Status}.')
        # Redirect back to complaints list
        return redirect('complaints_list')

    # For GET requests, redirect to complaints list (detail view is now handled via JavaScript)
    return redirect('complaints_list')
