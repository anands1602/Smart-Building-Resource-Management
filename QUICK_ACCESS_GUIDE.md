# Quick Access Guide - Complaint Management System

## 🎯 For Admin Users

### Access Complaint Management
**URL**: `http://localhost:8000/adminhome/complaints/`

**Features Available**:
1. ✅ View all complaints submitted by users
2. ✅ Filter complaints by status
3. ✅ View complaint details
4. ✅ Update complaint status
5. ✅ Track complaint history

### Admin Complaint Pages

#### 1. Complaints List Page
- **URL**: `/adminhome/complaints/`
- **Purpose**: View all complaints at a glance
- **Features**:
  - List of all complaints with user details
  - Status filters (New, Read, In Progress, Resolved)
  - Quick statistics (Total, New, Resolved)
  - Click any complaint to view details

#### 2. Complaint Detail Page
- **URL**: `/adminhome/complaint/{complaint_id}/`
- **Purpose**: View full complaint and manage status
- **Features**:
  - Full complaint description
  - Complainant information
  - Related shop details
  - Status update form
  - Shop admin's reply (if any)

---

## 👥 For Regular Users

### Submit a Complaint
**URL**: `http://localhost:8000/user/add_complaint/`

**Steps**:
1. Go to the complaint form
2. Your email is auto-filled
3. Select a shop from your bookings
4. Write detailed complaint description
5. Click "Submit Complaint"

**Requirements**:
- Must be a registered user
- Must have at least one approved booking
- Can only complain about shops you've booked

### Form Features
- ✅ Email pre-filled automatically
- ✅ Only shows shops you've booked
- ✅ Complaint linked to your account
- ✅ System tracks complaint date

---

## 🔄 Complaint Status Workflow

```
┌─────────┐     ┌──────────┐     ┌─────────────┐     ┌──────────┐
│   New   │ --> │   Read   │ --> │ In Progress │ --> │ Resolved │
│  🔴     │     │   📖     │     │    ⏳        │     │   ✅     │
└─────────┘     └──────────┘     └─────────────┘     └──────────┘
```

**Status Descriptions**:
- **New** 🔴: Complaint just submitted, not yet reviewed
- **Read** 📖: Admin has viewed the complaint
- **In Progress** ⏳: Admin is actively working on resolving
- **Resolved** ✅: Issue has been resolved and closed

---

## 📊 Admin Dashboard Stats

The admin can see at a glance:
- **Total Complaints**: All complaints ever submitted
- **New Complaints**: Unreviewed complaints needing attention
- **Resolved Complaints**: Successfully resolved issues

---

## 🔐 Security & Privacy

✅ **User Authentication**:
- Only logged-in users can submit complaints
- Complaints are linked to user accounts
- Admin can see all complaints across all users

✅ **Data Protection**:
- User information protected
- Email addresses verified
- Complaint history maintained

✅ **Access Control**:
- Only admin can view all complaints
- Users see only their own submission confirmation
- Shop admins can see related complaints (feature available)

---

## 🚀 System Requirements

### Python Packages Needed:
- Django (already installed)
- No additional packages required for complaints

### Database Tables:
- `user_complaintmodel` (auto-created by Django)

---

## 📝 Database Migration

To activate the new complaint features, run:

```bash
# Step 1: Create migration files
python manage.py makemigrations user

# Step 2: Apply migrations
python manage.py migrate
```

---

## 🆘 Troubleshooting

### Issue: Shops not appearing in complaint form
**Solution**: Make sure you have at least one approved booking
- Go to "My Bookings"
- Check if any booking has status "Approved"
- Only approved bookings show their shops in complaint form

### Issue: Cannot submit complaint
**Solution**: 
- Ensure you're logged in as a registered user
- Check if you have at least one approved shop booking
- Fill all required fields (email, complaint text, shop)

### Issue: Admin cannot see complaints
**Solution**:
- Visit `/adminhome/complaints/`
- Ensure you're logged in as admin
- Check if any complaints exist in the system

---

## 📞 Support

For additional help:
1. Check ADMIN_COMPLAINT_MANAGEMENT_GUIDE.md
2. Review IMPLEMENTATION_SUMMARY.md
3. Contact system administrator

---

## ✨ Key Features Summary

| Feature | Available | Status |
|---------|-----------|--------|
| User Submit Complaint | ✅ | Active |
| Admin View All Complaints | ✅ | Active |
| Filter by Status | ✅ | Active |
| Update Status | ✅ | Active |
| Shop Filtering | ✅ | Active |
| User Linking | ✅ | Active |
| Email Pre-fill | ✅ | Active |

---

**Version**: 1.0  
**Last Updated**: March 25, 2026  
**Status**: ✅ Production Ready

