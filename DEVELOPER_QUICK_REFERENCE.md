# Shop Booking System - Developer Quick Reference

## 🚀 Quick Start Checklist

### Before Using the System
- [ ] Run `python manage.py makemigrations`
- [ ] Run `python manage.py migrate`
- [ ] Test the system with a client user
- [ ] Verify all URLs are accessible

### File Locations
```
Models:      BuildingManagement/shopadmin/models.py
Forms:       BuildingManagement/user/bookingforms.py
Views:       BuildingManagement/user/views.py
URLs:        BuildingManagement/user/urls.py
Templates:   BuildingManagement/Template/*.html
```

---

## 🔧 API Reference

### Views & Functions

#### 1. `shop_booking(request, shopid)`
**Purpose**: Render booking form and handle booking submission
**URL**: `/user/shop_booking/<shopid>/`
**Method**: GET, POST
**Required Login**: Yes
**Returns**: 
- GET: Booking form template
- POST: Redirects to booking_confirmation

**Context Variables**:
```python
{
    'form': ShopBookingForm,
    'shop': Occup_Shop_dt object,
    'building': Building_model object,
}
```

---

#### 2. `booking_confirmation(request, bookingid)`
**Purpose**: Display booking confirmation details
**URL**: `/user/booking_confirmation/<bookingid>/`
**Method**: GET
**Required Login**: Yes
**Returns**: Confirmation page template

**Context Variables**:
```python
{
    'booking': ShopBooking object,
}
```

---

#### 3. `my_bookings(request)`
**Purpose**: Display user's all bookings
**URL**: `/user/my_bookings/`
**Method**: GET
**Required Login**: Yes
**Returns**: Bookings dashboard template

**Context Variables**:
```python
{
    'bookings': QuerySet of ShopBooking objects,
}
```

---

#### 4. `cancel_booking(request, bookingid)`
**Purpose**: Handle booking cancellation
**URL**: `/user/cancel_booking/<bookingid>/`
**Method**: GET, POST
**Required Login**: Yes
**Returns**: 
- GET: Cancellation confirmation page
- POST: Redirects to my_bookings

**Context Variables**:
```python
{
    'booking': ShopBooking object,
}
```

---

### Model: ShopBooking

#### Fields
```python
User              # ForeignKey(Clientmodel)
Shop              # ForeignKey(Occup_Shop_dt)
Building          # ForeignKey(Building_model)
Full_name         # CharField(max_length=100)
Email             # EmailField()
Contact_no        # CharField(max_length=15)
Company_name      # CharField(max_length=100, null=True)
Business_type     # CharField(max_length=100)
Expected_start_date  # DateField()
Expected_end_date    # DateField(null=True)
Number_of_employees  # PositiveIntegerField(default=1)
Message           # TextField(null=True)
Status            # CharField (pending/approved/rejected/cancelled)
Admin_notes       # TextField(null=True)
created_at        # DateTimeField(auto_now_add=True)
updated_at        # DateTimeField(auto_now=True)
approved_at       # DateTimeField(null=True)
```

#### Methods
```python
get_Status_display()     # Returns readable status
__str__()                # Returns booking string representation
```

---

### Form: ShopBookingForm

#### Fields
```python
Full_name                # TextInput
Email                    # EmailInput
Contact_no               # TextInput
Company_name             # TextInput (optional)
Business_type            # TextInput
Expected_start_date      # DateInput
Expected_end_date        # DateInput (optional)
Number_of_employees      # NumberInput
Message                  # Textarea (optional)
```

#### Validation Methods
```python
clean()  # Validates date ranges and logic
```

---

## 📝 Template Variables Reference

### Shop_Booking.html
```django
{{ form }}                    # ShopBookingForm instance
{{ shop.Shop_no }}            # Shop number
{{ shop.Shop_holder_name }}   # Holder name
{{ shop.Shop_business }}      # Business type
{{ shop.Floor_no }}           # Floor number
{{ shop.Shop_area }}          # Shop area
{{ shop.Carpet_area }}        # Carpet area
{{ shop.Average_rent }}       # Monthly rent
{{ shop.Is_rent }}            # Is available for rent
{{ building.Building_name }}  # Building name
{{ building.Building_address }} # Address
```

### Booking_Confirmation.html
```django
{{ booking.id }}              # Booking ID
{{ booking.created_at }}      # Created timestamp
{{ booking.Full_name }}       # User's full name
{{ booking.Email }}           # User's email
{{ booking.Contact_no }}      # Contact number
{{ booking.Business_type }}   # Business type
{{ booking.Expected_start_date }}  # Start date
{{ booking.Expected_end_date }}    # End date
{{ booking.Number_of_employees }}  # Employee count
{{ booking.Status }}          # Booking status
{{ booking.get_Status_display }}   # Readable status
{{ booking.Shop }}            # Related shop object
{{ booking.Building }}        # Related building object
```

### My_Bookings.html
```django
{% for booking in bookings %}
  {{ booking.Shop.Shop_no }}
  {{ booking.Shop.Shop_holder_name }}
  {{ booking.Building.Building_name }}
  {{ booking.Business_type }}
  {{ booking.Expected_start_date }}
  {{ booking.Status }}
  {{ booking.get_Status_display }}
  {{ booking.created_at }}
{% endfor %}
```

---

## 🔄 URL Patterns

### User App URLs
```python
path('shop_booking/<int:shopid>/', views.shop_booking, name='shop_booking')
path('booking_confirmation/<int:bookingid>/', views.booking_confirmation, name='booking_confirmation')
path('my_bookings/', views.my_bookings, name='my_bookings')
path('cancel_booking/<int:bookingid>/', views.cancel_booking, name='cancel_booking')
```

### Template Tags
```django
{% url 'shop_booking' shopid=shop.id %}
{% url 'booking_confirmation' bookingid=booking.id %}
{% url 'my_bookings' %}
{% url 'cancel_booking' bookingid=booking.id %}
```

---

## 🔐 Authentication & Permissions

### Login Required Views
```python
@login_required(login_url='Login')
def shop_booking(request, shopid):
    ...

@login_required(login_url='Login')
def booking_confirmation(request, bookingid):
    ...

@login_required(login_url='Login')
def my_bookings(request):
    ...

@login_required(login_url='Login')
def cancel_booking(request, bookingid):
    ...
```

### Permission Checks
```python
# Check if user is a client
client = Clientmodel.objects.get(Login=request.user)

# Check if booking belongs to user
if booking.User != client and not request.user.is_staff:
    # Deny access
    
# Check if booking is pending (for cancellation)
if booking.Status != 'pending':
    # Cannot cancel
```

---

## 🎨 CSS Classes & Styling

### Button Classes
```css
.btn-view-details          /* Purple button */
.btn-book-now              /* Green button */
.btn-submit                /* Green submit button */
.btn-cancel                /* Red cancel button */
.btn-details               /* Purple details button */
.btn-book                  /* Green book button */
```

### Status Badge Classes
```css
.status-badge.pending      /* Yellow badge */
.status-badge.approved     /* Green badge */
.status-badge.rejected     /* Red badge */
.status-badge.cancelled    /* Gray badge */
```

### Card Classes
```css
.shop-card                 /* Shop listing card */
.booking-card              /* Booking card */
.form-container            /* Form container */
.cancel-card               /* Cancellation card */
.success-badge             /* Success badge */
```

---

## 📋 Common Tasks

### Task 1: Add a New Booking
```python
from shopadmin.models import ShopBooking
from login.models import Clientmodel

client = Clientmodel.objects.get(Login=request.user)
booking = ShopBooking.objects.create(
    User=client,
    Shop=shop,
    Building=building,
    Full_name="John Doe",
    Email="john@example.com",
    Contact_no="1234567890",
    Business_type="Retail",
    Expected_start_date=date.today(),
    Number_of_employees=2,
    Status='pending'
)
```

### Task 2: Get All Bookings for a User
```python
client = Clientmodel.objects.get(Login=request.user)
bookings = ShopBooking.objects.filter(User=client)
```

### Task 3: Get Pending Bookings for Admin
```python
pending_bookings = ShopBooking.objects.filter(Status='pending')
```

### Task 4: Approve a Booking
```python
booking = ShopBooking.objects.get(id=booking_id)
booking.Status = 'approved'
booking.approved_at = datetime.now()
booking.Admin_notes = "Approved by Admin"
booking.save()
```

### Task 5: Update Booking Status
```python
booking.Status = 'rejected'  # or 'approved', 'cancelled', 'pending'
booking.Admin_notes = "Reason for rejection"
booking.save()
```

---

## 🐛 Debugging Tips

### Enable Django Debug Mode
```python
# settings.py
DEBUG = True
```

### View Query Logs
```python
from django.db import connection
from django.test.utils import CaptureQueriesContext

with CaptureQueriesContext(connection) as queries:
    # Your code here
    pass
print(queries)
```

### Test Views Directly
```python
from django.test import Client
client = Client()
response = client.get('/user/my_bookings/')
print(response.status_code)
print(response.context)
```

### Check Form Validation
```python
form = ShopBookingForm(data={...})
if not form.is_valid():
    print(form.errors)
```

---

## 📊 Database Queries

### Count Bookings by Status
```python
from django.db.models import Count
from shopadmin.models import ShopBooking

counts = ShopBooking.objects.values('Status').annotate(count=Count('Status'))
```

### Get Popular Shops
```python
from django.db.models import Count

popular = ShopBooking.objects.filter(
    Status='approved'
).values('Shop').annotate(
    bookings=Count('id')
).order_by('-bookings')[:10]
```

### Get Bookings This Month
```python
from datetime import datetime, timedelta

month_ago = datetime.now() - timedelta(days=30)
recent_bookings = ShopBooking.objects.filter(
    created_at__gte=month_ago
)
```

---

## ✅ Validation Examples

### Validate Start Date Not in Past
```python
from datetime import date

if booking.Expected_start_date < date.today():
    print("Error: Date cannot be in the past")
```

### Validate Email Format
```python
from django.core.validators import validate_email
from django.core.exceptions import ValidationError

try:
    validate_email(booking.Email)
except ValidationError:
    print("Error: Invalid email format")
```

### Validate Phone Number
```python
import re

if not re.match(r'^\d{10,15}$', booking.Contact_no):
    print("Error: Phone number must be 10-15 digits")
```

---

## 🔗 Related Models

### Clientmodel (from login app)
```python
Login              # OneToOneField(User)
FirstName          # CharField
LastName           # CharField
Email              # EmailField
MobileNumber       # CharField
Address            # TextField
Gender             # CharField
```

### Occup_Shop_dt (from shopadmin app)
```python
Shop_no            # IntegerField (auto-generated)
Shop_holder_name   # CharField
Shop_business      # CharField
Floor_no           # IntegerField
Shop_area          # CharField
Carpet_area        # CharField
Is_rent            # BooleanField
Average_rent       # IntegerField
Building           # ForeignKey(Building_model)
facilities         # ManyToManyField(Facility_model)
```

### Building_model (from shopadmin app)
```python
Building_name      # CharField
Building_address   # TextField
Contact_number     # CharField
Email              # EmailField
Website            # CharField
Building_type      # ForeignKey(Buildingtype_model)
```

---

## 📚 Useful Django Shortcuts

```python
# Get object or return 404
get_object_or_404(ShopBooking, id=1)

# Get or create
booking, created = ShopBooking.objects.get_or_create(...)

# Filter with multiple conditions
ShopBooking.objects.filter(Status='pending', User=client)

# Exclude records
ShopBooking.objects.exclude(Status='cancelled')

# Order by
ShopBooking.objects.all().order_by('-created_at')

# Select related (for foreign keys)
ShopBooking.objects.select_related('User', 'Shop', 'Building')

# Prefetch related (for many-to-many)
ShopBooking.objects.prefetch_related('Shop__facilities')

# Count
ShopBooking.objects.count()

# Exists
ShopBooking.objects.filter(...).exists()

# First/Last
ShopBooking.objects.first()
ShopBooking.objects.last()
```

---

## 🧪 Unit Testing Template

```python
from django.test import TestCase, Client
from django.contrib.auth.models import User
from login.models import Clientmodel
from shopadmin.models import ShopBooking, Building_model, Occup_Shop_dt

class ShopBookingTestCase(TestCase):
    def setUp(self):
        # Create test data
        self.user = User.objects.create_user(username='test', password='test123')
        self.client_obj = Clientmodel.objects.create(
            Login=self.user,
            FirstName='Test',
            LastName='User',
            Email='test@example.com',
            MobileNumber='1234567890'
        )
        
    def test_booking_creation(self):
        # Test booking creation
        booking = ShopBooking.objects.create(
            User=self.client_obj,
            Full_name='Test',
            Email='test@example.com',
            Contact_no='1234567890',
            Business_type='Retail',
            Expected_start_date='2026-03-01',
            Number_of_employees=1
        )
        self.assertEqual(booking.Status, 'pending')
        
    def test_booking_view(self):
        # Test view access
        client = Client()
        client.login(username='test', password='test123')
        response = client.get('/user/my_bookings/')
        self.assertEqual(response.status_code, 200)
```

---

## 💡 Performance Tips

1. **Use select_related for Foreign Keys**
   ```python
   ShopBooking.objects.select_related('Shop', 'Building', 'User')
   ```

2. **Use prefetch_related for Many-to-Many**
   ```python
   ShopBooking.objects.prefetch_related('Shop__facilities')
   ```

3. **Index Frequently Searched Fields**
   Already done in model with database constraints

4. **Paginate Large Result Sets**
   ```python
   from django.core.paginator import Paginator
   paginator = Paginator(bookings, 25)  # 25 per page
   page = paginator.get_page(1)
   ```

5. **Cache Frequently Accessed Data**
   ```python
   from django.views.decorators.cache import cache_page
   @cache_page(60 * 5)  # Cache for 5 minutes
   def view_name(request):
       ...
   ```

---

## 🎓 Learning Resources

### Django Documentation
- Models: https://docs.djangoproject.com/en/stable/topics/db/models/
- Forms: https://docs.djangoproject.com/en/stable/topics/forms/
- Views: https://docs.djangoproject.com/en/stable/topics/http/views/
- Templates: https://docs.djangoproject.com/en/stable/topics/templates/

### Bootstrap Documentation
- Components: https://getbootstrap.com/docs/5.3/components/
- Grid: https://getbootstrap.com/docs/5.3/layout/grid/

### Bootstrap Icons
- Icon Library: https://icons.getbootstrap.com/

---

**Happy Coding! 🚀**


