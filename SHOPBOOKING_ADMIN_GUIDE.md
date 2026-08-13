# ShopBooking Admin Panel - Complete Guide

## Overview

The ShopBooking model is now fully integrated into Django's admin panel with comprehensive booking management and approval/rejection functionality.

---

## ✨ Admin Features

### 1. Booking List View
**Features:**
- ✅ View all bookings at a glance
- ✅ Color-coded status indicators
- ✅ Quick filters by status, date, building
- ✅ Search by name, email, shop, building
- ✅ Sort by any column
- ✅ Date hierarchy navigation

**Columns Displayed:**
- Booking Reference (#BK{id}-{date})
- Customer Name
- Shop Information (number & holder name)
- Business Type
- Expected Start Date
- Status (with color coding)
- Submission Date

### 2. Booking Detail View
**Sections:**
- Booking Reference (auto-generated ID)
- User Information (name, email, contact)
- Business Information (shop, building, company, business type)
- Booking Dates (start, end, employee count)
- Additional Information (customer message)
- Status & Approval (with admin notes)
- Timestamps (creation, update, approval)

### 3. Bulk Actions
**Three Quick Actions:**
- ✅ **Approve** - Approve pending bookings (sets status to 'approved' & approval timestamp)
- ❌ **Reject** - Reject pending bookings (sets status to 'rejected')
- 🚫 **Cancel** - Cancel bookings (for pending or approved bookings)

### 4. Status Colors

| Status | Color | Meaning |
|--------|-------|---------|
| Pending | 🟡 Orange (#FFC107) | Awaiting review |
| Approved | 🟢 Green (#28A745) | Booking confirmed |
| Rejected | 🔴 Red (#DC3545) | Booking declined |
| Cancelled | ⚪ Gray (#6C757D) | User cancelled |

---

## 🔍 Filtering Options

### Available Filters

**By Status:**
- Pending (default view for new bookings)
- Approved
- Rejected
- Cancelled

**By Date:**
- Created date range (date hierarchy)
- Expected start date
- Submission timeline

**By Building:**
- Filter bookings by building
- Related buildings only

**By User:**
- Filter by customer
- Related users only

### Quick Search

Search by:
- Customer full name
- Email address
- Contact number
- Shop holder name
- Building name
- Company name

---

## 📋 Booking Status Workflow

```
User Creates Booking
        ↓
Status: PENDING ← Admin Review Needed
        ↓
    ┌───┴────┐
    ↓        ↓
 APPROVED  REJECTED
    ↓        ↓
    └───┬────┘
        ↓
  Booking Complete

Or:

User Creates Booking
        ↓
Status: PENDING
        ↓
User Cancels
        ↓
Status: CANCELLED
```

---

## 🎯 Admin Tasks

### Task 1: View All Pending Bookings

1. Go to **Admin Panel** → **ShopBooking**
2. Default view shows all bookings
3. Click **Status** filter → Select **"pending"**
4. See list of bookings awaiting review

**Action Buttons Available:**
- ✅ Approve
- ❌ Reject
- 🚫 Cancel

### Task 2: Approve a Single Booking

**Method 1: From List View**
1. Select checkbox(es) next to booking(s)
2. From dropdown: Select "✅ Approve selected bookings"
3. Click **Go**
4. Confirmation message displayed

**Method 2: From Detail View**
1. Click on booking to open details
2. Change **Status** dropdown to "approved"
3. (Optional) Add notes in **Admin_notes**
4. Click **Save**
5. **approved_at** timestamp auto-filled

### Task 3: Reject a Booking

1. Select booking(s) from list
2. Action dropdown → "❌ Reject selected bookings"
3. Click **Go**
4. Status changes to "rejected"
5. Customer can view rejection in their bookings

### Task 4: Add Admin Notes

1. Open booking detail view
2. Scroll to **Status & Approval** section
3. Enter notes in **Admin_notes** field:
   - Example: "Approved - awaiting document verification"
   - Example: "Rejected - shop already booked for this period"
   - Example: "Pending documents from customer"
4. Click **Save**
5. Notes visible only to admin

### Task 5: View Booking Details

1. Click on any booking in the list
2. Complete booking information displayed:
   - Booking reference number
   - Customer information
   - Shop details
   - Booking dates
   - Customer message (if any)
   - Current status with color coding
   - All timestamps

### Task 6: Track Approval History

1. Click on "approved" booking
2. View **approved_at** field:
   - Shows exact date & time of approval
   - Blank for pending/rejected bookings
3. See **created_at** for submission time
4. See **updated_at** for last modification

---

## 🔒 Field Restrictions

### Read-Only Fields
These fields **cannot be edited**:
- User (client who made booking)
- created_at (submission time)
- updated_at (last update time)
- Booking Details Display (informational only)

### Locked for Approved/Rejected/Cancelled Bookings
When booking status is "approved", "rejected", or "cancelled":
- ✅ Can still add/edit **Admin_notes**
- ✅ Can still edit **Status** (if needed to correct)
- ❌ Cannot edit shop, building, or customer details
- ❌ Cannot edit booking dates or information

### Editable Fields
- Status (pending → approved/rejected/cancelled)
- Admin_notes (add notes at any time)
- Expected_end_date (if needed)

---

## 📊 Admin Dashboard Features

### List Display Customization

**Sort By:**
- Click column headers to sort
- Available sort columns:
  - Booking Reference
  - Full Name
  - Shop Information
  - Business Type
  - Start Date
  - Status
  - Created Date

**Pagination:**
- Change items per page (default: 100)
- Navigate between pages
- Total booking count shown

### Date Navigation

**Date Hierarchy:**
- Navigate by year → month → week → day
- Shows booking distribution over time
- Quick access to bookings from specific period

### Performance Optimization

**Database Optimization:**
- Queries optimized with select_related()
- Reduced database calls
- Faster list loading
- Efficient filtering

---

## 🚀 Common Admin Workflows

### Workflow 1: Morning Review

```
1. Go to Admin → ShopBooking
2. Filter by Status: "Pending" (or default)
3. Review pending bookings
4. For each booking:
   a. Click to view details
   b. Add admin notes if needed
   c. Approve ✅ or Reject ❌
5. Send notifications to customers (external process)
```

### Workflow 2: Batch Approval

```
1. Admin Panel → ShopBooking
2. Filter bookings by building or date
3. Shift+Click to select multiple bookings
4. Dropdown → "✅ Approve selected bookings"
5. Click Go
6. Multiple bookings approved at once
```

### Workflow 3: Handle Rejection

```
1. Click on problematic booking
2. In Admin_notes field, enter rejection reason:
   - "Shop already occupied for this period"
   - "Customer location restricted"
   - "Requires additional documentation"
3. Change Status to "Rejected"
4. Click Save
5. Customer sees rejection in their dashboard
```

### Workflow 4: Track Booking Progress

```
1. Search booking by customer name/email
2. Open booking details
3. Check:
   - Status timeline (created → approved → etc.)
   - Admin notes from each review
   - Booking dates and requirements
   - Customer contact for follow-up
```

---

## 📧 Integration Tips

### Send Approval Email (Code Example)

In a management command or signal:

```python
from django.core.mail import send_mail
from shopadmin.models import ShopBooking

def notify_approval(booking):
    subject = f"Booking Approved - Shop #{booking.Shop.Shop_no}"
    message = f"""
    Dear {booking.Full_name},
    
    Your booking has been approved!
    
    Booking Reference: #BK{booking.id}-{booking.created_at.strftime('%Y%m%d')}
    Shop: {booking.Shop.Shop_holder_name}
    Start Date: {booking.Expected_start_date}
    
    Next Steps:
    1. Review terms and conditions
    2. Schedule facility visit
    3. Finalize lease agreement
    
    Contact: support@buildingmgmt.com
    """
    
    send_mail(subject, message, 'noreply@buildingmgmt.com', [booking.Email])
```

### Send Rejection Email

```python
def notify_rejection(booking, reason):
    subject = f"Booking Declined - Shop #{booking.Shop.Shop_no}"
    message = f"""
    Dear {booking.Full_name},
    
    Unfortunately, your booking request has been declined.
    
    Reason: {reason}
    
    You can browse and book other available shops at:
    {your_app_url}/shop_list/
    
    For assistance: support@buildingmgmt.com
    """
    
    send_mail(subject, message, 'noreply@buildingmgmt.com', [booking.Email])
```

---

## 🔧 Advanced Admin Features

### Search Tips

**Exact Match:**
- Search: "John Doe" → finds exact matches
- Search: "john" → finds all Johns

**Email Search:**
- Search: "gmail.com" → finds all Gmail users
- Search: "john@example.com" → finds specific user

**Shop Search:**
- Search: "Shop Holder Name" → finds bookings for that shop
- Search: "#BK" → not directly searchable (use booking ID)

### Filter Combinations

**Scenario 1: All Pending Bookings in June**
```
1. Status Filter: "Pending"
2. Date Hierarchy: Select June 2026
3. View all pending bookings from June
```

**Scenario 2: All Approved Bookings for Building X**
```
1. Status Filter: "Approved"
2. Building Filter: Select "Building X"
3. View all approved bookings for that building
```

**Scenario 3: Bookings by Specific User**
```
1. User Filter: Select customer name
2. See all bookings by that customer
3. Track booking history
```

---

## 📊 Booking Statistics

### To Generate Reports

**Count by Status:**
```python
from shopadmin.models import ShopBooking
from django.db.models import Count

stats = ShopBooking.objects.values('Status').annotate(count=Count('Status'))
# Output: pending: 5, approved: 12, rejected: 2, cancelled: 1
```

**Bookings by Building:**
```python
building_stats = ShopBooking.objects.values('Building__Building_name').annotate(
    count=Count('id')
).order_by('-count')
```

**Approval Rate:**
```python
total = ShopBooking.objects.count()
approved = ShopBooking.objects.filter(Status='approved').count()
approval_rate = (approved / total * 100) if total > 0 else 0
```

---

## ⚠️ Important Notes

### Do NOT Edit
- ❌ User (linked to customer account)
- ❌ created_at (submission timestamp)
- ❌ updated_at (modification timestamp)
- ❌ Booking reference (auto-generated)

### Safe to Edit
- ✅ Status (for corrections)
- ✅ Admin_notes (for tracking)
- ✅ Expected_end_date (if customer requests change)
- ✅ Marked fields per business rules

### Backup Before Bulk Changes
- Always review before bulk approve/reject
- Verify filters are correct
- Consider exporting data before bulk operations

---

## 🆘 Troubleshooting

### Issue: Can't see ShopBooking in Admin
**Solution:**
1. Check migrations ran: `python manage.py migrate`
2. Verify admin.py has @admin.register decorator
3. Restart Django development server
4. Clear browser cache and refresh

### Issue: Status Change Not Saved
**Solution:**
1. Check user has "can_change_shopbooking" permission
2. Verify superuser privileges
3. Check for form validation errors
4. Review browser console for errors

### Issue: Filters Not Working
**Solution:**
1. Filters may need data to display
2. Create test bookings first
3. Refresh page after creating bookings
4. Check database has records

### Issue: Bulk Actions Failing
**Solution:**
1. Verify at least one item is selected
2. Check browser JavaScript enabled
3. Clear browser cache
4. Try selecting fewer items

---

## 🔐 Permissions

### Required Permissions
To access ShopBooking admin, user needs:
- `shopadmin.change_shopbooking` - Edit bookings
- `shopadmin.view_shopbooking` - View bookings
- `shopadmin.delete_shopbooking` - Delete bookings
- `shopadmin.add_shopbooking` - Create bookings

### Default Permissions
- **Staff users**: Can view only
- **Superusers**: Full access
- **Custom permissions**: Configurable in Django

---

## 📞 Support

For admin panel issues:
- Check Django admin documentation
- Review code comments in admin.py
- Test with sample data
- Contact development team

---

**The ShopBooking admin panel is ready to use!**

Go to: **Django Admin** → **ShopBooking** to start managing bookings.


