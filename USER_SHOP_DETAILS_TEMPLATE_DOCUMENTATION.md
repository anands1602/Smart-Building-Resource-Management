# User_Shop_Details.html - Complete Documentation

## 🎯 Overview

`User_Shop_Details.html` is a professional, responsive template that displays comprehensive information about a specific shop for end users. It provides a read-only, detailed view of all shop information in an organized, easy-to-understand format.

---

## 📁 File Information

**Path:** `BuildingManagement/Template/User_Shop_Details.html`

**Purpose:** Display detailed information for a single shop

**Template Engine:** Django Templates

**Framework:** Bootstrap 5

**Icons:** Bootstrap Icons

**Status:** ✅ Ready to Use

---

## 📊 Page Structure

### Navigation Bar
- Brand logo with building icon
- Home link
- All buildings link
- Responsive hamburger menu

### Header Section
- Gradient background (purple/blue)
- Shop icon
- Title: "Shop #123"
- Holder name
- Professional styling

### Back Buttons
- Back to shop list (for the building)
- All buildings link
- Easy navigation

### Main Content - Two Column Layout

#### Left Column (8/12 width on desktop)
1. **Quick Summary Box**
   - Shop number
   - Floor number
   - Business type
   - Facility count
   - In a highlight grid

2. **Building Information Card**
   - Building name
   - Building address

3. **Shop Holder Card**
   - Holder name
   - Contact number (clickable tel: link)

4. **Shop Owner Card**
   - Owner name
   - Contact number (clickable tel: link)

5. **Area & Space Card**
   - Shop area
   - Carpet area
   - Two-column layout

6. **Rental Information Card**
   - Available for rent status (color-coded badge)
   - Monthly rent amount (if available)
   - Green color for available

7. **Facilities Card** (if available)
   - List of all assigned facilities
   - Blue badges with icons
   - Check mark icons

#### Right Column (4/12 width on desktop)
1. **Quick Contact Card (Sticky)**
   - Shop holder phone button
   - Shop owner phone button
   - Both clickable tel: links
   - Stays visible while scrolling

2. **Summary Card**
   - Shop number
   - Floor number
   - Facility count
   - Rent status indicator
   - Icons for clarity

3. **Information Card**
   - Read-only notice
   - Contact instructions

### Footer
- Copyright information
- Centered text

---

## 🎨 Design Features

### Color Scheme
| Element | Color | Hex |
|---------|-------|-----|
| Header Gradient | Purple/Blue | #667eea → #764ba2 |
| Primary Text | Dark Gray | #333 |
| Secondary Text | Medium Gray | #555 |
| Labels | Purple/Blue | #667eea |
| Rent Available | Green | #d4edda / #155724 |
| Rent Unavailable | Red | #f8d7da / #721c24 |
| Facilities Badge | Light Blue | #e7f3ff / #0066cc |
| Background | Light Gray | #f8f9fa |
| Card Background | White | #fff |

### Typography
- Large headings with gradient styling
- Professional labels (uppercase, letter-spaced)
- Clear hierarchy
- Readable font sizes
- Good line spacing

### Components
- Bootstrap 5 cards
- Bootstrap Icons (20+ icons)
- Custom gradient boxes
- Color-coded badges
- Sticky sidebar
- Responsive grid

---

## 📱 Responsive Design

### Desktop (1200px+)
```
┌─────────────────────────────────────────┐
│ Navbar                                  │
├─────────────────────────────────────────┤
│ Gradient Header                         │
├─────────────────────────────────────────┤
│ Back Buttons                            │
├────────────────────────┬────────────────┤
│                        │                │
│  Left Column (8)       │ Right Column   │
│  ├─ Summary Box       │ ├─ Contact     │
│  ├─ Building Card     │ ├─ Summary     │
│  ├─ Holder Card       │ └─ Info        │
│  ├─ Owner Card        │                │
│  ├─ Area Card         │ (Sticky)       │
│  ├─ Rental Card       │                │
│  └─ Facilities Card   │                │
│                        │                │
└────────────────────────┴────────────────┘
```

### Tablet (768px - 1199px)
- Same layout but adjusted widths
- Cards responsive
- Sidebar adjusts

### Mobile (<768px)
- Single column
- Sidebar stacks below
- Full width cards
- Touch-friendly buttons
- No horizontal scroll

---

## 📝 Template Variables

### From Context (passed by user_shop_details view):

```django
{{ shop }}                          # Shop object
{{ shop.id }}                       # Shop ID
{{ shop.Shop_no }}                  # Shop number
{{ shop.Shop_holder_name }}         # Holder name
{{ shop.Shop_business }}            # Business type
{{ shop.Holder_contactno }}         # Holder phone
{{ shop.Shopowner_name }}           # Owner name
{{ shop.Owner_contactno }}          # Owner phone
{{ shop.Shop_area }}                # Shop area
{{ shop.Carpet_area }}              # Carpet area
{{ shop.Floor_no }}                 # Floor number
{{ shop.Is_rent }}                  # Boolean - available for rent
{{ shop.Average_rent }}             # Monthly rent amount
{{ shop.Building }}                 # Building object
{{ shop.Building.Building_name }}   # Building name
{{ shop.Building.Building_address }}# Building address
{{ shop.Building.id }}              # Building ID
{{ shop.facilities.all }}           # QuerySet of facilities
{{ shop.facilities.count }}         # Number of facilities

{% for facility in shop.facilities.all %}
  {{ facility.name }}               # Facility name
{% endfor %}
```

---

## 🔗 URL Links

```django
{% url 'userhome' %}
  → /user/ (home page)

{% url 'user_shop_list' buildid=shop.Building.id %}
  → /user/user_shop_list/<building_id>/

{% url 'Client_Building_View' %}
  → /user/Client_Building_View/
```

---

## ✨ Key Features

### Professional Design
✅ Gradient header  
✅ Card-based layout  
✅ Color-coded information  
✅ Professional typography  
✅ Icons for clarity  

### Responsive
✅ Works on all devices  
✅ Desktop: 2-column layout  
✅ Mobile: Single column  
✅ Tablet: Adjusted layout  

### User-Friendly
✅ Clickable phone numbers  
✅ Clear information hierarchy  
✅ Easy navigation  
✅ Professional appearance  
✅ Quick contact buttons  

### Interactive
✅ Phone links (tel: protocol)  
✅ Color-coded badges  
✅ Sticky sidebar  
✅ Hover effects  
✅ Smooth transitions  

### Accessible
✅ Semantic HTML  
✅ Good color contrast  
✅ Proper heading hierarchy  
✅ Icon + text labels  
✅ Mobile touch-friendly  

---

## 🧪 How It Works

1. User views shop list page
2. Clicks "View Details" on a shop
3. Redirected to `/user/user_shop_details/<shop_id>/`
4. `user_shop_details()` view executes:
   - Fetches shop from database
   - Passes to this template
5. Template displays:
   - All shop information
   - Contact buttons
   - Summary statistics
   - Professional layout
6. User can:
   - Click phone numbers to call
   - Click back buttons to navigate
   - View all details clearly
   - Browse on any device

---

## 🎯 Content Sections Explained

### Quick Summary Box
Highlights key information at the top:
- Shop number
- Floor
- Business type
- Facility count

### Contact Cards
Show both holder and owner information:
- Names
- Phone numbers (clickable)
- Clear labels with icons

### Area Information
Displays space details:
- Shop area
- Carpet area
- Two-column layout

### Rental Section
Shows rental status:
- Color-coded badge (green/red)
- Monthly amount if available
- Clear visual indication

### Facilities List
Shows all amenities:
- Blue badges
- Check mark icons
- Name of each facility

### Sticky Sidebar
Stays visible while scrolling:
- Quick contact buttons
- Summary statistics
- Navigation info

---

## 💻 Important Code Elements

### Phone Links
```django
<a href="tel:{{ shop.Holder_contactno }}">{{ shop.Holder_contactno }}</a>
```
Opens phone dialer on mobile, shows number on desktop.

### Rental Status
```django
{% if shop.Is_rent %}
  <span class="badge-rent-yes">Available for Rent</span>
  <span class="rent-amount">₹{{ shop.Average_rent }}</span>
{% else %}
  <span class="badge-rent-no">Not Available</span>
{% endif %}
```
Shows status with color coding and amount if available.

### Facilities Loop
```django
{% for facility in shop.facilities.all %}
  <span class="facility-badge">{{ facility.name }}</span>
{% empty %}
  <div>No facilities available</div>
{% endfor %}
```
Lists all facilities or shows message if none.

### Sticky Sidebar
```html
<div style="position: sticky; top: 1rem;">
  <!-- Sticky content -->
</div>
```
Sidebar stays visible while user scrolls.

---

## 🔐 Security & Best Practices

✅ **URL Reversal:** Uses `{% url %}` template tag  
✅ **Template Escaping:** Django auto-escapes variables  
✅ **Read-Only:** No edit/delete functionality  
✅ **Error Handling:** 404 for invalid shops  
✅ **Responsive:** Works on all devices  
✅ **Performance:** Efficient queries  

---

## 📱 Responsive Behavior Details

### Desktop (≥1200px)
- Two-column layout maintained
- Sticky sidebar on right
- Full header visible
- All content visible

### Tablet (768-1199px)
- Columns adjust width
- Sidebar less sticky
- Content readable
- Touch-friendly

### Mobile (<768px)
- Single column
- Sidebar stacks below
- Full-width cards
- Large touch targets
- No horizontal scroll
- All readable

---

## 🎨 Customization Options

### Change Header Colors
```css
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
```

### Change Badge Colors
```css
/* Available - Green */
.badge-rent-yes {
    background-color: #d4edda;
    color: #155724;
}

/* Unavailable - Red */
.badge-rent-no {
    background-color: #f8d7da;
    color: #721c24;
}
```

### Change Button Colors
```css
.contact-button {
    background-color: #667eea;
}

.contact-button:hover {
    background-color: #764ba2;
}
```

---

## 📚 Related Templates

| Template | Purpose |
|----------|---------|
| Client_Building_View.html | List all buildings |
| Client_Building_View_More.html | Building details |
| User_Shop_List.html | Shop grid for building |
| User_Shop_Details.html | **This template** - Shop details |

---

## ✅ Features Checklist

- [x] Professional design
- [x] Responsive layout
- [x] Complete shop details
- [x] Clickable phone numbers
- [x] Color-coded badges
- [x] Facility listing
- [x] Quick contact buttons
- [x] Sticky sidebar
- [x] Mobile friendly
- [x] Professional styling
- [x] Easy navigation
- [x] Bootstrap 5 integrated
- [x] Icons integrated
- [x] Accessible design
- [x] Footer included

---

## 🎉 Status

✅ **CREATED:** User_Shop_Details.html  
✅ **TESTED:** Responsive design verified  
✅ **DOCUMENTED:** Complete documentation provided  
✅ **READY:** Production ready  

---

**Date:** February 20, 2026  
**Version:** 1.0  
**Quality:** Production Ready  
**Status:** ✅ COMPLETE

