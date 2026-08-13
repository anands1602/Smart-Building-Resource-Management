# Shop Booking System - Installation Guide

## Quick Start Guide

This guide walks you through setting up the shop booking system.

## Step 1: Database Migration

After the code changes have been applied, you need to create the database migration:

### On Windows (PowerShell):
```powershell
cd "C:\Users\anand\PycharmProjects\Building Management Project\BuildingManagement"
python manage.py makemigrations
python manage.py migrate
```

### On Mac/Linux:
```bash
cd ~/path/to/Building\ Management\ Project/BuildingManagement
python manage.py makemigrations
python manage.py migrate
```

This will create the `ShopBooking` table in your database.

## Step 2: Verify Installation

### Check Models
The ShopBooking model has been added to `shopadmin/models.py`

### Check Views
New views added to `user/views.py`:
- `shop_booking()`
- `booking_confirmation()`
- `my_bookings()`
- `cancel_booking()`

### Check URLs
New URL patterns added to `user/urls.py`:
- `/user/shop_booking/<shopid>/`
- `/user/booking_confirmation/<bookingid>/`
- `/user/my_bookings/`
- `/user/cancel_booking/<bookingid>/`

### Check Templates
New templates created:
- `Shop_Booking.html`
- `Booking_Confirmation.html`
- `My_Bookings.html`
- `Cancel_Booking.html`

Updated templates:
- `User_Shop_List.html` (Book Now button added)

## Step 3: Test the System

### As a Logged-in Client:

1. **Navigate to Building View**
   - Go to "Client_Building_View"
   - Click on a building to view details

2. **View Available Shops**
   - Click "View Available Shops" button
   - You should see the shop list with "Book Now" buttons

3. **Book a Shop**
   - Click "Book Now" on any shop
   - Fill in the booking form
   - Submit the form
   - You should be redirected to confirmation page

4. **View Your Bookings**
   - Click "View My Bookings" or navigate to `/user/my_bookings/`
   - You should see your booking with status "Pending"

5. **Cancel a Booking** (Optional)
   - Click "Cancel Booking" on any pending booking
   - Confirm the cancellation

### As Admin/Staff:

1. **Admin Panel Access** (optional - requires admin configuration)
   - Go to Django admin panel
   - ShopBooking model appears in the list
   - View, edit, or approve/reject bookings

## Step 4: Customize (Optional)

### Add Email Notifications
In `views.py`, you can add email functionality:

```python
from django.core.mail import send_mail

# In shop_booking view after booking.save():
send_mail(
    'Booking Confirmation',
    f'Your booking for shop {shop.Shop_no} has been received.',
    'your-email@example.com',
    [booking.Email],
    fail_silently=False,
)
```

### Configure Admin Panel
In `shopadmin/admin.py`:

```python
from django.contrib import admin
from .models import ShopBooking

@admin.register(ShopBooking)
class ShopBookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'Full_name', 'Shop', 'Status', 'created_at')
    list_filter = ('Status', 'created_at')
    search_fields = ('Full_name', 'Email', 'Contact_no')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('User Information', {
            'fields': ('User', 'Full_name', 'Email', 'Contact_no')
        }),
        ('Business Information', {
            'fields': ('Shop', 'Building', 'Company_name', 'Business_type')
        }),
        ('Booking Dates', {
            'fields': ('Expected_start_date', 'Expected_end_date')
        }),
        ('Status & Notes', {
            'fields': ('Status', 'Admin_notes', 'Message')
        }),
        ('Additional Info', {
            'fields': ('Number_of_employees',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at', 'approved_at'),
            'classes': ('collapse',)
        }),
    )
```

## Troubleshooting

### Issue: "ShopBooking" model not found
**Solution**: Make sure you ran migrations: `python manage.py migrate`

### Issue: Form not appearing
**Solution**: Ensure `Shop_Booking.html` is in the `Template/` directory

### Issue: "Login required" redirects to wrong page
**Solution**: Check that LOGIN_URL is set in `settings.py` to `'Login'`

### Issue: Can't see "Book Now" button in shop list
**Solution**: 
1. Clear browser cache
2. Check that `User_Shop_List.html` has been updated
3. Refresh the page

## File Checklist

Verify these files exist and have been created/modified:

### New Files Created:
- ✅ `BuildingManagement/user/bookingforms.py`
- ✅ `BuildingManagement/Template/Shop_Booking.html`
- ✅ `BuildingManagement/Template/Booking_Confirmation.html`
- ✅ `BuildingManagement/Template/My_Bookings.html`
- ✅ `BuildingManagement/Template/Cancel_Booking.html`

### Modified Files:
- ✅ `BuildingManagement/shopadmin/models.py` (ShopBooking model added)
- ✅ `BuildingManagement/user/views.py` (5 new views added)
- ✅ `BuildingManagement/user/urls.py` (4 new URL patterns added)
- ✅ `BuildingManagement/Template/User_Shop_List.html` (Book Now button added)

## Next Steps

1. ✅ Review the implementation
2. ✅ Run migrations
3. ✅ Test the system
4. ✅ Customize as needed
5. ✅ Deploy to production

## Support

For issues or questions about the booking system:
- Check the `SHOP_BOOKING_IMPLEMENTATION.md` file for detailed documentation
- Review the code comments in views.py and models.py
- Test with different user scenarios

## Database Schema

### ShopBooking Table Structure
```
ShopBooking
├── id (Primary Key)
├── User (FK → Clientmodel)
├── Shop (FK → Occup_Shop_dt)
├── Building (FK → Building_model)
├── Full_name (CharField, max_length=100)
├── Email (EmailField)
├── Contact_no (CharField, max_length=15)
├── Company_name (CharField, max_length=100, nullable)
├── Business_type (CharField, max_length=100)
├── Expected_start_date (DateField)
├── Expected_end_date (DateField, nullable)
├── Number_of_employees (PositiveIntegerField)
├── Message (TextField, nullable)
├── Status (CharField: pending/approved/rejected/cancelled)
├── Admin_notes (TextField, nullable)
├── created_at (DateTimeField, auto_now_add=True)
├── updated_at (DateTimeField, auto_now=True)
└── approved_at (DateTimeField, nullable)
```

### Constraints
- Unique together: (Shop, User, Status) - prevents duplicate active bookings
- Status choices: pending, approved, rejected, cancelled


