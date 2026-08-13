from django.db import models
from django.db import transaction, IntegrityError

from adminhome.models import Facility_model


# Building model (kept in this app). Use string references for cross-app FKs where needed.
class Building_model(models.Model):
    Building_name = models.CharField(max_length=50, null=True)
    Building_address = models.TextField(null=True)
    Number_of_floors = models.PositiveIntegerField(null=True)
    Number_of_shop = models.PositiveIntegerField(null=True)
    Society_name = models.CharField(max_length=50, null=True)
    Contact_number = models.CharField(max_length=20, null=True)
    Website = models.CharField(max_length=200, null=True)
    Email = models.EmailField(max_length=100, null=True)
    Establish_year = models.CharField(max_length=12, null=True)
    # referenced models from other apps are referred to by string to avoid circular imports
    Building_type = models.ForeignKey('adminhome.Buildingtype_model', on_delete=models.CASCADE, null=True, blank=True)
    Area = models.CharField(max_length=50, null=True)
    Builder = models.ForeignKey('login.Buildermodel', on_delete=models.CASCADE, null=True, blank=True)
    Description = models.TextField(null=True, blank=True)
    Is_active = models.BooleanField(default=False)
    Is_lift = models.BooleanField(null=True, blank=True)
    Is_firesafety = models.BooleanField(null=True, blank=True)
    Image = models.FileField(upload_to="Images", max_length=200, null=True, blank=True)
    Image1 = models.FileField(upload_to="Images", max_length=200, null=True, blank=True)
    Image2 = models.FileField(upload_to="Images", max_length=200, null=True, blank=True)

    def __str__(self):
        return self.Building_name or f"Building {self.pk}"


# Facility model for shops
class Facility(models.Model):
    name = models.CharField(max_length=100, unique=True, null=False)
    description = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Facility"
        verbose_name_plural = "Facilities"
        ordering = ["name"]

    def __str__(self):
        return self.name


# Occup_Shop_dt model reflecting the provided schema
class Occup_Shop_dt(models.Model):

    # Shop_no: will be auto-generated if not provided. Allow null/blank at the ORM level so form can omit it.
    Shop_no = models.IntegerField(null=True, blank=True, help_text="Shop number (auto-generated)")
    Shop_holder_name = models.CharField(max_length=50, null=False)
    Shop_business = models.CharField(max_length=50, null=False)
    Holder_contactno = models.CharField(max_length=15, null=False)
    Shopowner_name = models.CharField(max_length=50, null=False)
    Owner_contactno = models.CharField(max_length=15, null=False)
    Shop_area = models.CharField(max_length=25, null=False)
    Carpet_area = models.PositiveIntegerField(max_length=25, null=False)
    Status = models.CharField(default='Inactive',max_length=25, null=False)

    # Many-to-many relation to Facility (added to allow selection and display of facilities)
    facilities = models.ManyToManyField(Facility_model, blank=True)

    # Is_rent: bit(2) not null -> mapping to BooleanField. If you need multi-state, replace with IntegerField/choices.
    Is_rent = models.BooleanField(null=False, default=False)

    Average_rent = models.IntegerField(null=False, default=0)

    # Building_id: FK to Building_model in this app
    Building = models.ForeignKey('shopadmin.Building_model', on_delete=models.CASCADE, null=True, blank=True)

    Floor_no = models.IntegerField(null=False)





    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Occupancy Shop"
        verbose_name_plural = "Occupancy Shops"
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(fields=['Building', 'Shop_no'], name='unique_shop_per_building')
        ]

    def __str__(self):
        return f"Shop {self.Shop_no} - {self.Shop_holder_name}"

    def _generate_next_shop_no(self):
        """Compute the next Shop_no within the same building (or global if Building is None)."""
        qs = Occup_Shop_dt.objects
        # use getattr to avoid static analysis warnings about the implicit 'Building_id' attribute
        building_id = getattr(self, 'Building_id', None)
        if building_id is None:
            # fallback: if Building relation present, use its pk
            building = getattr(self, 'Building', None)
            building_id = building.pk if building is not None else None

        if building_id is not None:
            qs = qs.filter(Building_id=building_id)
        else:
            qs = qs.filter(Building__isnull=True)
        # exclude self when editing
        if self.pk:
            qs = qs.exclude(pk=self.pk)
        max_row = qs.aggregate(models.Max('Shop_no'))
        max_no = max_row.get('Shop_no__max') or 0
        return (max_no or 0) + 1

    def save(self, *args, **kwargs):
        # If Shop_no not provided, generate it. Retry on IntegrityError to handle rare race conditions.
        attempts = 0
        while True:
            if not self.Shop_no:
                # compute next available
                self.Shop_no = self._generate_next_shop_no()
            try:
                with transaction.atomic():
                    super().save(*args, **kwargs)
                break
            except IntegrityError:
                # likely unique constraint violation due to concurrent insert; retry a few times
                attempts += 1
                if attempts >= 5:
                    raise
                # clear Shop_no so it will be recomputed and try again
                self.Shop_no = None
                continue


# ServiceProvider model
class ServiceProvider(models.Model):
    Servprov_name = models.CharField(max_length=30, null=False)
    Contact_person = models.CharField(max_length=20, null=False)
    Contact_no = models.CharField(max_length=15, null=False)

    NoOf_person = models.PositiveIntegerField(null=False)
    Monthly_amount = models.IntegerField(null=False, default=0)
    Account_no = models.CharField(max_length=30, null=False)
    Bank_name = models.CharField(max_length=50, null=False)
    Servicetype = models.ForeignKey('adminhome.Service_model', on_delete=models.CASCADE, null=True, blank=True)
    Building = models.ForeignKey('shopadmin.Building_model', on_delete=models.CASCADE, null=True, blank=True)
    Description = models.CharField(max_length=500, null=False, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Service Provider"
        verbose_name_plural = "Service Providers"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.Servprov_name} - {self.Contact_person}"


# Advertise model for advertisements
class Advertise(models.Model):
    APPROVAL_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    Advertise_name = models.CharField(max_length=30, null=False)
    Advertise_description = models.CharField(max_length=255, null=False)
    Start_date = models.DateField(null=False)
    End_date = models.DateField(null=False)
    Image1 = models.FileField(upload_to="Images", max_length=200, null=True, blank=True)

    Is_paid = models.BooleanField(default=False)
    Is_active = models.BooleanField(default=False)
    # Approval status - replaces simple Is_active field
    Approval_status = models.CharField(max_length=20, choices=APPROVAL_CHOICES, default='pending')

    # optional relations
    Shop = models.ForeignKey('shopadmin.Occup_Shop_dt', on_delete=models.SET_NULL, null=True, blank=True)
    Building = models.ForeignKey('shopadmin.Building_model', on_delete=models.SET_NULL, null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Advertise"
        verbose_name_plural = "Advertises"
        ordering = ['-Start_date']
        # ensure valid date range could be enforced at application-level

    def __str__(self):
        return f"{self.Advertise_name} ({self.Start_date} - {self.End_date})"


# Committee model for building committees
class Committee(models.Model):
    Committee_name = models.CharField(max_length=20, null=False)
    President = models.CharField(max_length=20, null=False)
    Vice_president = models.CharField(max_length=20, null=False)
    Secretary = models.CharField(max_length=20, null=False)
    Joint_secretary = models.CharField(max_length=20, null=False)
    Treasurer = models.CharField(max_length=20, null=False)
    Director1 = models.CharField(max_length=20, null=False)
    Director2 = models.CharField(max_length=20, null=False)
    Director3 = models.CharField(max_length=20, null=False)
    Director4 = models.CharField(max_length=20, null=False)
    Director5 = models.CharField(max_length=20, null=False)
    Building = models.ForeignKey('Building_model', on_delete=models.CASCADE, null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Committee"
        verbose_name_plural = "Committees"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.Committee_name} - {self.Building.Building_name if self.Building else 'No Building'}"

