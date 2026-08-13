import django.utils.timezone
from django.db import models

from login.models import Clientmodel
from shopadmin.models import Occup_Shop_dt


# Create your models here.



# Shop Booking model
class ShopBooking(models.Model):
    BOOKING_STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('cancelled', 'Cancelled'),
    ]

    # References
    User = models.ForeignKey('login.Clientmodel', on_delete=models.CASCADE, null=True, blank=True)
    Shop = models.ForeignKey('shopadmin.Occup_Shop_dt', on_delete=models.CASCADE, related_name='bookings')
    Building = models.ForeignKey('shopadmin.Building_model', on_delete=models.CASCADE, null=True, blank=True)

    # Booking Details
    Full_name = models.CharField(max_length=100, null=False)
    Email = models.EmailField(null=False)
    Contact_no = models.CharField(max_length=15, null=False)
    Company_name = models.CharField(max_length=100, null=True, blank=True)
    Business_type = models.CharField(max_length=100, null=False)

    # Booking Information
    Expected_start_date = models.DateField(null=False)
    Expected_end_date = models.DateField(null=True, blank=True)
    Number_of_employees = models.PositiveIntegerField(default=1)

    # Additional Information
    Message = models.TextField(null=True, blank=True, help_text="Additional message or requirements")
    Status = models.CharField(max_length=20, choices=BOOKING_STATUS_CHOICES, default='pending')

    # Admin Notes
    Admin_notes = models.TextField(null=True, blank=True)

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    approved_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        verbose_name = "Shop Booking"
        verbose_name_plural = "Shop Bookings"
        ordering = ["-created_at"]
        unique_together = ['Shop', 'User', 'Status']  # Prevent duplicate active bookings

    def __str__(self):
        return f"Booking for {self.Shop} by {self.Full_name} ({self.Status})"

STATUS_CHOICES = [
    ('New', 'New'),
    ('Read', 'Read'),
    ('In Progress', 'In Progress'),
    ('Resolved', 'Resolved'),
]


class ComplaintModel(models.Model):
    # User who filed the complaint
    User = models.ForeignKey('login.Clientmodel', on_delete=models.CASCADE, null=True, blank=True)

    Compl_date = models.DateField(default=django.utils.timezone.now)   # complaint date
    Email = models.EmailField()       # email of complainant
    Complaints = models.TextField()  # complaint text
    Status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='New')      # status of complaint
    Shop = models.ForeignKey(Occup_Shop_dt, on_delete=models.CASCADE, null=True, blank=True)   # foreign key (can later be linked to Shop model)

    # Reply fields
    Reply = models.TextField(blank=True, null=True)  # shop admin reply to complaint
    Reply_date = models.DateField(blank=True, null=True)  # date of reply

    def __str__(self):
        return f"Complaint from {self.Email} on {self.Compl_date} - {self.Status}"

    class Meta:
        ordering = ['-Compl_date']





