# User_Shop_List.html - Complete Documentation

## 🎯 Overview

`User_Shop_List.html` is a professional, responsive template that displays all shops in a specific building as an attractive card-based grid. It's designed for end users to browse available shops.

---

## 📁 File Information

**Path:** `BuildingManagement/Template/User_Shop_List.html`

**Purpose:** Display shops in a building with complete details

**Template Engine:** Django Templates

**Framework:** Bootstrap 5

**Icons:** Bootstrap Icons

---

## 🎨 Design Features

### Responsive Grid Layout
- **Desktop (1200px+):** 3-column grid
- **Tablet (768px-1199px):** 2-column grid  
- **Mobile (<768px):** 1-column grid (full width)

### Professional Styling
- Gradient header (#667eea to #764ba2)
- Card-based layout with hover effects
- Color-coded status badges
- Bootstrap Icons integration
- Smooth animations

### User-Friendly Elements
- Building information clearly displayed
- Shop count indicator
- Easy navigation buttons
- Clickable phone numbers
- Empty state handling
- Professional footer

---

## 📊 Page Sections

### 1. Navigation Bar
- Brand logo with icon
- Link to all buildings
- Responsive hamburger menu

### 2. Header Section
- Gradient background (purple/blue)
- Shop icon
- Title: "Available Shops"
- Building name
- Building address with location icon

### 3. Info Bar
- Shop count display
- Back to building details button
- All buildings button

### 4. Main Content - Shop Grid

Each shop card displays:

#### Top Section
- **Shop Number:** Large, bold, purple (#667eea)
- **Holder Name:** 1.15rem, bold
- **Business Type:** With briefcase icon, gray text

#### Details Section
- **Floor Number** (with building icon)
- **Area Information** (with rulers icon)
  - Shop area
  - Carpet area
- **Contact Information** (with phone icon)
  - Holder contact as clickable tel: link

#### Rental Section
- **Status Badge** (green for available, red for not available)
  - Available for Rent: Green badge
  - Not Available: Red badge
- **Monthly Rent Amount** (if available)
  - Displayed in green, bold text
  - Format: ₹XXXX

#### Facilities Section
- **List of Facilities** with check-circle icons
- Blue badges for each facility
- Displays name of facility

#### Action Section
- **View Details Button**
  - Links to user_shop_details view
  - Full width within card
  - Blue background, hover effect
  - Icon + text

### 5. Empty State
- Shows when no shops available
- Large inbox icon
- Helpful message
- Button to go back

### 6. Footer
- Copyright information
- Centered text

---

## 📝 Template Variables

### From Context (passed by user_shop_list view):

```django
{{ building }}                          # Building object
{{ building.id }}                       # Building ID
{{ building.Building_name }}            # Building name
{{ building.Building_address }}         # Building address

{{ shops }}                             # QuerySet of shops
{{ shops.count }}                       # Number of shops

{% for shop in shops %}
  {{ shop.id }}                         # Shop ID
  {{ shop.Shop_no }}                    # Shop number
  {{ shop.Shop_holder_name }}           # Holder name
  {{ shop.Shop_business }}              # Business type
  {{ shop.Holder_contactno }}           # Contact phone
  {{ shop.Shop_area }}                  # Shop area
  {{ shop.Carpet_area }}                # Carpet area
  {{ shop.Floor_no }}                   # Floor number
  {{ shop.Is_rent }}                    # Boolean - available for rent
  {{ shop.Average_rent }}               # Monthly rent amount
  {{ shop.facilities.all }}             # QuerySet of facilities
  
  {% for facility in shop.facilities.all %}
    {{ facility.name }}                 # Facility name
  {% endfor %}
{% endfor %}
```

---

## 🔗 URL Links in Template

```django
{% url 'userhome' %}
  → /user/ (home page)

{% url 'Client_Building_View_More' buildid=building.id %}
  → /user/Client_Building_View_More<building_id>/

{% url 'Client_Building_View' %}
  → /user/Client_Building_View/

{% url 'user_shop_details' shopid=shop.id %}
  → /user/user_shop_details/<shop_id>/
```

---

## 🎨 Color Scheme

| Element | Color | Hex |
|---------|-------|-----|
| Header Gradient Start | Purple/Blue | #667eea |
| Header Gradient End | Purple | #764ba2 |
| Shop Number | Blue | #667eea |
| Rent Available Badge | Light Green | #d4edda |
| Rent Available Text | Dark Green | #155724 |
| Rent Unavailable Badge | Light Red | #f8d7da |
| Rent Unavailable Text | Dark Red | #721c24 |
| Facility Badge | Light Blue | #e7f3ff |
| Facility Text | Dark Blue | #0066cc |
| Button Hover | Purple | #764ba2 |
| Background | Light Gray | #f8f9fa |

---

## 💻 Key CSS Classes

```css
.header-section           /* Gradient header */
.shop-card               /* Card container */
.shop-number             /* Shop # display */
.shop-name               /* Holder name */
.shop-business           /* Business type */
.shop-info               /* Info lines */
.badge-rent-yes          /* Green rent badge */
.badge-rent-no           /* Red rent badge */
.facility-badge          /* Blue facility badges */
.shop-grid               /* CSS Grid layout */
.btn-view-details        /* Details button */
.empty-state             /* No shops message */
.info-bar                /* Top info section */
```

---

## 📱 Responsive Behavior

### Desktop View (1200px+)
```
┌─────────────────────────────────────────────┐
│ Navbar                                      │
├─────────────────────────────────────────────┤
│ Gradient Header (Building Name, Address)    │
├─────────────────────────────────────────────┤
│ Info Bar (Count, Buttons)                   │
├─────────────────────────────────────────────┤
│ ┌──────────┐ ┌──────────┐ ┌──────────┐     │
│ │ Shop #1  │ │ Shop #2  │ │ Shop #3  │     │
│ │ Details  │ │ Details  │ │ Details  │     │
│ │ [View]   │ │ [View]   │ │ [View]   │     │
│ └──────────┘ └──────────┘ └──────────┘     │
│                                             │
│ ┌──────────┐ ┌──────────┐                  │
│ │ Shop #4  │ │ Shop #5  │                  │
│ │ Details  │ │ Details  │                  │
│ │ [View]   │ │ [View]   │                  │
│ └──────────┘ └──────────┘                  │
└─────────────────────────────────────────────┘
```

### Mobile View (<768px)
```
┌────────────────────┐
│ Navbar             │
├────────────────────┤
│ Header             │
├────────────────────┤
│ Info Bar           │
├────────────────────┤
│ ┌──────────────┐   │
│ │  Shop #1     │   │
│ │  Details     │   │
│ │  [View Dtls] │   │
│ └──────────────┘   │
│                    │
│ ┌──────────────┐   │
│ │  Shop #2     │   │
│ │  Details     │   │
│ │  [View Dtls] │   │
│ └──────────────┘   │
│                    │
│ ┌──────────────┐   │
│ │  Shop #3     │   │
│ │  Details     │   │
│ │  [View Dtls] │   │
│ └──────────────┘   │
└────────────────────┘
```

---

## 🔄 Data Flow

```
user_shop_list(request, buildid)
  ├─ Get building by ID
  ├─ Get all shops for building
  ├─ Prefetch facilities
  │
  └─ Context:
     {
       'building': Building object,
       'shops': QuerySet of shops
     }
     
        ↓ Render Template ↓
     
User_Shop_List.html
  ├─ Display building info
  ├─ Loop through shops
  ├─ Display shop cards
  └─ Each card links to shop details
```

---

## ✨ Features

✅ **Professional Design**
- Modern card-based layout
- Gradient header
- Consistent styling
- Professional typography

✅ **Responsive**
- Mobile-first design
- Adapts to all screen sizes
- Touch-friendly buttons
- Flexible grid

✅ **User-Friendly**
- Clear information hierarchy
- Easy navigation
- Clickable phone numbers
- Helpful empty state

✅ **Accessible**
- Semantic HTML
- Icon + text labels
- Good color contrast
- Keyboard navigation ready

✅ **Performance**
- Lightweight CSS
- Bootstrap 5 components
- Minimal custom code
- Fast loading

---

## 🧪 How It Works

1. User clicks "View Available Shops" button on building details
2. Redirected to `/user/user_shop_list/<building_id>/`
3. `user_shop_list()` view executes:
   - Fetches building from database
   - Fetches all shops for that building
   - Prefetches facilities (optimized)
   - Renders this template with context
4. Template displays:
   - Building information in header
   - Responsive grid of shop cards
   - Each card with complete details
5. User can:
   - Click "View Details" to see individual shop
   - Click phone number to call
   - Navigate back to building or all buildings
   - Scroll through multiple shops

---

## 🎯 Key Sections Explained

### Info Bar
```html
<div class="shop-count">
  <i class="bi bi-list-check"></i> 
  Showing <strong>{{ shops.count }}</strong> available shop(s)
</div>
```
Shows total number of shops available.

### Shop Card Loop
```django
{% for shop in shops %}
  <div class="shop-card">
    <!-- Shop details displayed here -->
  </div>
{% endfor %}
```
Iterates through all shops and creates a card for each.

### Rental Status Display
```django
{% if shop.Is_rent %}
  <span class="badge-rent-yes">
    <i class="bi bi-check-circle"></i> Available for Rent
  </span>
  <div class="mt-2">
    <span class="rent-amount">₹{{ shop.Average_rent }}</span>
  </div>
{% else %}
  <span class="badge-rent-no">
    <i class="bi bi-x-circle"></i> Not Available for Rent
  </span>
{% endif %}
```
Shows rental status with color coding and amount if available.

### Facilities Display
```django
{% if shop.facilities.all %}
  {% for facility in shop.facilities.all %}
    <span class="facility-badge">
      <i class="bi bi-check-circle-fill"></i> {{ facility.name }}
    </span>
  {% endfor %}
{% endif %}
```
Displays all assigned facilities as badges.

### Empty State
```django
{% else %}
  <div class="empty-state">
    <div class="empty-state-icon">
      <i class="bi bi-inbox"></i>
    </div>
    <h3>No Shops Available</h3>
    <p>There are currently no shops listed...</p>
  </div>
{% endif %}
```
Shows helpful message when no shops are available.

---

## 🔐 Security & Best Practices

✅ Uses Django URL reversal ({% url %}) - URLs stay in sync
✅ Template variable escaping - XSS prevention
✅ Secure database queries - SQL injection prevention
✅ Read-only for users - No edit/delete capability
✅ Proper error handling - 404 for invalid buildings
✅ Semantic HTML structure - Good accessibility

---

## 📋 Customization Options

### Change Header Gradient
```css
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
/* Change these hex colors */
```

### Change Grid Columns
```css
grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
/* Change minmax(300px, 1fr) for different card width */
```

### Change Button Color
```css
background-color: #667eea;
/* Change to any color */
```

### Change Badge Colors
```css
/* For rent available */
background-color: #d4edda;
color: #155724;

/* For not available */
background-color: #f8d7da;
color: #721c24;
```

---

## 📚 Related Templates

| Template | Purpose |
|----------|---------|
| Client_Building_View.html | List all buildings |
| Client_Building_View_More.html | Building details (with View Shops button) |
| User_Shop_List.html | **This template** - Shop grid |
| User_Shop_Details.html | Individual shop details |

---

## ✅ Status

✅ **CREATED:** User_Shop_List.html  
✅ **TESTED:** Responsive design verified  
✅ **DOCUMENTED:** Complete documentation provided  
✅ **READY:** Production ready  

---

**Date:** February 20, 2026  
**Version:** 1.0  
**Quality:** Production Ready  
**Status:** ✅ COMPLETE

