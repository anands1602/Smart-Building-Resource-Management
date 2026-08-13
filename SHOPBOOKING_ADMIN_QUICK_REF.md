# 🎯 ShopBooking Admin - Quick Reference Card

## Access Admin
```
URL: http://localhost:8000/admin/
App: Shopadmin → ShopBookings
```

---

## Status Colors

| Status | Color | Action |
|--------|-------|--------|
| Pending | 🟡 Orange | Review & Approve/Reject |
| Approved | 🟢 Green | ✅ Complete |
| Rejected | 🔴 Red | ❌ Not booked |
| Cancelled | ⚪ Gray | 🚫 User cancelled |

---

## Quick Actions

### Approve Booking
```
1. Select booking(s)
2. Action: "✅ Approve selected bookings"
3. Click Go
```

### Reject Booking
```
1. Select booking(s)
2. Action: "❌ Reject selected bookings"
3. Click Go
```

### Cancel Booking
```
1. Select booking(s)
2. Action: "🚫 Cancel selected bookings"
3. Click Go
```

---

## Quick Filters

```
Status       → Filter by pending/approved/rejected/cancelled
Date         → Browse by year/month/week/day
Building     → Filter by building name
Customer     → Filter by user
```

---

## Quick Search

Search by:
- Name (full or partial)
- Email address
- Phone number
- Shop name
- Building name
- Company name

---

## Important Fields

**Read-Only:**
- User (customer)
- created_at
- updated_at
- Booking Reference

**Locked if Approved:**
- Shop
- Building
- Customer details

**Always Editable:**
- Status
- Admin_notes

---

## Booking Reference Format

```
#BK{BookingID}-{YYYYMMDD}

Example: #BK42-20260225
```

---

## Keyboard Shortcuts

```
Shift + Click  → Select range of bookings
Ctrl/Cmd + A   → Select all visible
Click Header   → Sort by that column
```

---

## Stats at a Glance

| Metric | Where | How |
|--------|-------|-----|
| Total Bookings | List view | Count shown |
| By Status | Filter dropdown | Select status |
| By Building | Filter dropdown | Select building |
| By Date | Date hierarchy | Click year/month |

---

## Next Steps

1. Go to `/admin/`
2. Click ShopBooking
3. Review pending bookings
4. Approve or reject
5. Add notes
6. Save changes

---

**For detailed guide: SHOPBOOKING_ADMIN_GUIDE.md**


