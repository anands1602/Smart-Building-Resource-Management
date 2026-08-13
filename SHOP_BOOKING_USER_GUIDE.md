# Shop Booking System - User Guide

## User Journey & Features

### 1. Browse Buildings
**URL**: `/user/Client_Building_View/`

Users can see all available buildings with their details:
- Building name, address, amenities
- "View Available Shops" button

---

### 2. View Building Details
**URL**: `/user/Client_Building_View_More/<buildid>/`

Shows detailed building information with:
- Building description and images
- Contact information
- Number of shops available
- Link to view shops in that building

---

### 3. Browse Available Shops
**URL**: `/user/user_shop_list/<buildid>/`

**Features**:
- Grid view of all shops in the building
- Shop information displayed:
  - Shop number (#)
  - Holder name
  - Business type
  - Floor number
  - Area and carpet area
  - Contact number
  - Rental status and monthly rent
  - Available facilities

**Action Buttons**:
- **View Details** - Links to shop details page (purple button)
- **Book Now** - Opens booking form (green button)
  - Shows login prompt if not authenticated

---

### 4. Book a Shop
**URL**: `/user/shop_booking/<shopid>/`

**Features**:
- Professional booking form
- Shop information preview card showing:
  - Shop number
  - Holder name
  - Business type
  - Floor number
  - Area details
  - Monthly rent

**Form Sections**:

#### Personal Information
- Full Name (required, auto-filled)
- Email Address (required, auto-filled)
- Contact Number (required, auto-filled)

#### Business Information
- Company Name (optional)
- Type of Business (required)

#### Booking Dates
- Expected Start Date (required, date picker)
- Expected End Date (optional)

#### Additional Details
- Number of Employees (required, minimum 1)
- Message/Additional Requirements (optional, textarea)

**Validation**:
- Start date cannot be in the past
- End date must be after start date
- All required fields must be filled
- Email format validation
- Contact number format validation

**Sidebar Information**:
- List of required fields
- 4-step booking process explanation
- Help and support information

---

### 5. Booking Confirmation
**URL**: `/user/booking_confirmation/<bookingid>/`

**Displays**:
- Success message and badge
- Booking reference number: `#BK{id}-{date}`
- Complete booking details
- Shop information
- Building information
- Submitted user information
- What happens next timeline:
  1. Request Submitted ✓
  2. Under Review
  3. Confirmation Email
  4. Further Details

**Current Status**:
- Shows "Pending" status
- Current booking stage

**Action Buttons**:
- View My Bookings
- Back to Buildings

---

### 6. My Bookings Dashboard
**URL**: `/user/my_bookings/`

**Features**:
- View all user's bookings
- Shows booking count
- Each booking card displays:

**Booking Information**:
- Shop number and building name
- Status badge (Pending, Approved, Rejected, Cancelled)
- Business type
- Expected start and end dates
- Booking submission time
- Booking reference ID

**Personal Information** (in each card):
- Your full name
- Your email (clickable mailto link)
- Your contact number (clickable tel link)
- Your company name (if provided)

**Action Buttons** (per booking):
- View Shop Details
- Cancel Booking (only for pending bookings)
- View All Shops in Building

**Status Indicators**:
- **Pending** (Yellow badge) - Awaiting admin review
- **Approved** (Green badge) - Booking confirmed
- **Rejected** (Red badge) - Booking declined
- **Cancelled** (Gray badge) - User cancelled booking

---

### 7. Cancel Booking
**URL**: `/user/cancel_booking/<bookingid>/`

**Features**:
- Confirmation page before cancellation
- Shows complete booking details
- Warning about consequences
- Requires confirmation checkbox
- Submit button disabled until confirmed

**Warnings Listed**:
- Action cannot be reversed
- Booking will be marked as cancelled
- Shop may become available for others
- Cannot recover the booking

**After Confirmation**:
- Status changes to "Cancelled"
- Redirects back to My Bookings
- Success message displayed

---

## Shop Details View
**URL**: `/user/user_shop_details/<shopid>/`

Shows:
- Complete shop information
- Facilities available
- Contact details
- Rental information
- Owner information
- Tenant information

---

## Design Features

### Color Scheme
- **Purple (#667eea)**: Primary color, details button, forms
- **Green (#28a745)**: Booking buttons, approved status, success
- **Red (#dc3545)**: Cancel buttons, rejected status
- **Orange (#ffc107)**: Pending status
- **Gray (#6c757d)**: Secondary buttons

### Responsive Design
- Mobile-friendly layouts
- Touch-friendly buttons
- Readable on all screen sizes
- Adaptive grid layouts

### Icons Used
- Building: `<i class="bi bi-building"></i>`
- Shop: `<i class="bi bi-shop"></i>`
- Calendar: `<i class="bi bi-calendar"></i>`
- Briefcase: `<i class="bi bi-briefcase"></i>`
- Check Circle: `<i class="bi bi-check-circle"></i>`
- Eye: `<i class="bi bi-eye"></i>`
- List: `<i class="bi bi-list-check"></i>`
- Trash: `<i class="bi bi-trash"></i>`

---

## Security Features

### Authentication
- All booking functions require login
- Redirects to login page if not authenticated
- Login URL: `Login`

### Authorization
- Users can only view their own bookings
- Users can only cancel their own pending bookings
- Staff can view all bookings

### Data Protection
- CSRF tokens on all forms
- Secure form submission via POST
- Email validation
- Contact number validation

---

## Form Validation

### Date Validation
✅ Start date cannot be in the past
✅ End date must be after start date
✅ Date format: DD/MM/YYYY (from date picker)

### Contact Validation
✅ Email format validation
✅ Phone number max 15 characters
✅ All contact fields required for booking

### Text Validation
✅ Full name required (max 100 chars)
✅ Business type required (max 100 chars)
✅ Company name optional (max 100 chars)
✅ Message optional (unlimited text)

---

## Booking Status Workflow

```
User Creates Booking
        ↓
Status: PENDING
        ↓
Admin Reviews Booking
        ↓
    ┌───┴───┐
    ↓       ↓
APPROVED  REJECTED
    ↓
User Notified
```

Or:

```
User Creates Booking
        ↓
Status: PENDING
        ↓
User Cancels Booking
        ↓
Status: CANCELLED
```

---

## Booking Reference Number Format

Format: `#BK{BookingID}-{YYYYMMDD}`

Example: `#BK42-20240225`

This format helps:
- Unique identification
- Easy tracking
- Date reference

---

## FAQ

### Q: Can I edit my booking after submission?
**A**: No, but you can cancel and create a new one if the status is still "Pending".

### Q: How long does approval take?
**A**: Typically 24-48 hours. You'll receive an email notification.

### Q: Can I book multiple shops?
**A**: Yes, you can book different shops or the same shop at different times.

### Q: What if my booking is rejected?
**A**: You'll receive a notification. You can browse and book other available shops.

### Q: Can I cancel an approved booking?
**A**: Only pending bookings can be cancelled through the user interface. For approved bookings, contact support.

---

## Contact & Support

For issues or questions:
- **Email**: support@buildingmgmt.com
- **Phone**: +91-XXXX-XXXX-XXXX
- **Website**: www.buildingmgmt.com

---

## Tips for Users

1. **Before Booking**:
   - Review all shop details and facilities
   - Check if the location and rental fit your needs
   - Make sure your contact information is current

2. **When Booking**:
   - Provide accurate business type
   - Include any special requirements in the message
   - Double-check dates before submitting

3. **After Booking**:
   - Save your booking reference number
   - Check your email for confirmation
   - Monitor "My Bookings" for status updates
   - Don't hesitate to contact support if needed

---

## System Requirements

**Browser Support**:
- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

**Screen Sizes**:
- Desktop: 1024px and above (optimal)
- Tablet: 768px - 1024px (supported)
- Mobile: Below 768px (fully responsive)

**Internet**:
- Stable internet connection required
- Minimum 1 Mbps recommended


