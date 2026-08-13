# Admin Complaint Management Guide

## Overview
Admin users can now view and manage all complaints submitted by users in the Building Management System.

## Features

### 1. View All Complaints
- **URL**: `/adminhome/complaints/`
- **Access**: Admin Dashboard → Complaints
- **Display**: List of all complaints with filters

### 2. Filter by Status
The admin can filter complaints by the following statuses:
- **New** 🔴 - Newly submitted complaints
- **Read** 📖 - Complaints that have been viewed
- **In Progress** ⏳ - Complaints being handled
- **Resolved** ✅ - Complaints that have been resolved

### 3. View Complaint Details
- Click on any complaint to view full details
- **URL**: `/adminhome/complaint/{complaint_id}/`
- View includes:
  - Complainant information (name, email)
  - Shop details (if applicable)
  - Complete complaint description
  - Current status
  - Shop admin's reply (if any)

### 4. Update Complaint Status
From the complaint detail page, admin can:
- Change complaint status to any of the predefined statuses
- Track complaint progress
- Mark as resolved when issue is fixed

## User Complaint Submission

### User Side
Users can now submit complaints with:
- **Automatic filters**: Only shops where they have approved bookings are shown
- **Automatic email pre-fill**: User's email is pre-filled
- **User reference**: System automatically links complaint to user account
- **Shop selection**: User selects the shop related to their complaint

### Form Fields
1. **Email** - Auto-filled from user account
2. **Shop** - Filtered to show only booked shops
3. **Complaint Description** - Detailed description of the issue

## Status Flow

```
New → Read → In Progress → Resolved
```

### Status Definitions
- **New**: Just submitted, not yet reviewed by admin
- **Read**: Admin has seen the complaint
- **In Progress**: Admin is working on resolving it
- **Resolved**: Issue has been resolved and closed

## Admin Dashboard Features

### Statistics
The admin complaints page shows:
- Total number of complaints
- Count of new complaints
- Count of resolved complaints

### Search & Filter
- Filter by status using quick-access buttons
- View complaint details instantly
- Track complaint history

## Related Models

### ComplaintModel
```python
- User (ForeignKey to Clientmodel)
- Email
- Complaints (TextField)
- Shop (ForeignKey to Occup_Shop_dt)
- Status (New/Read/In Progress/Resolved)
- Compl_date (complaint date)
- Reply (shop admin reply)
- Reply_date (reply date)
```

## URLs

| Feature | URL | Name |
|---------|-----|------|
| List all complaints | `/adminhome/complaints/` | `complaints_list` |
| View complaint detail | `/adminhome/complaint/{id}/` | `complaint_detail` |

## Next Steps

1. **Shop Admin Reply**: Shop admins will be able to reply to complaints
2. **Notification System**: Email notifications when complaint status changes
3. **Analytics**: Complaints analytics and reporting

## Help & Support

For any issues or questions about the complaint management system, contact the system administrator.

